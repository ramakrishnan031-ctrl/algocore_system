"""Section G: (a) section 17 covers every UNKNOWN / NOT ESTABLISHED statement and every H34 list item;
(b) section 18 carries every part AUDIT point once under its own ID, with its text (similarity test)."""
import sys, re, difflib
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
S = lines('ASSEMBLY/A11_STUDY_2026-12-12.md')
s17 = next(n for n, l in enumerate(S) if l.startswith('## 17.')); s18 = next(n for n, l in enumerate(S) if l.startswith('## 18.'))
s19 = next(n for n, l in enumerate(S) if l.startswith('## 19.'))
T17 = '\n'.join(S[s17:s18]); T18 = S[s18:s19]
def expand(s):
    out = []
    for a, b in re.findall(r'(P\d-S\d{3})(?:\s*(?:to|-)\s*(?:P\d-)?S?(\d{3}))?', s):
        if b: out += ['%sS%03d' % (a[:3], n) for n in range(int(a[4:]), int(b) + 1)]
        else: out.append(a)
    return set(out + re.findall(r'P\d-M\d\d', s))
ids17 = expand(T17); idsall = expand('\n'.join(S))
EVB = {}
for p in PARTS:
    for i, l0, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk); EVB[i] = (p, l0, fin)
unk = [i for i, (p, l0, fin) in EVB.items() if re.match(r'^- \S+ \[?UNKNOWN / NOT ESTABLISHED', fin[0])]
print('(a) statements labelled UNKNOWN / NOT ESTABLISHED:', len(unk))
miss = [i for i in unk if i not in ids17]
print('    not cited in section 17:', len(miss))
for i in miss: print('     ', i, EVB[i][1], '| cited elsewhere in STUDY:', i in idsall, '|', norm(' '.join(EVB[i][2]))[:150])
# H34 list items vs map rows
maprows = {}
for l in S[s17:s18]:
    m = re.match(r'^\| (P\d-S\d{3}[^|]*) \| (.*) \|$', l)
    if m: maprows[m.group(1)] = m.group(2)
for sid, key in [('P7-S116', 'P7-S116'), ('P1-S158', 'P1-S158'), ('P2-S206', 'P2-S206'), ('P4-S185', 'P4-S135, P4-S185'), ('P5-S117', 'P5-S117'), ('P6-S137', 'P6-S137')]:
    txt = ' '.join(EVB[sid][2])
    src = re.findall(r'(?:^|\s|;\s?)\((\d{1,2}|[a-z])\)\s', txt)
    seen = []
    for x in src:
        if x not in seen: seen.append(x)
    row = maprows.get(key, '')
    mp = re.findall(r'\((\d{1,2}|[a-z])\)', row)
    rng = re.findall(r'\(([a-z])\) to \(([a-z])\)', row)
    for a, b in rng: mp += [chr(c) for c in range(ord(a), ord(b) + 1)]
    print('   %s: source items %d %s | map items %s | missing from map %s' % (sid, len(seen), ''.join(seen) if len(seen[0]) == 1 else ','.join(seen), len(set(mp)), [x for x in seen if x not in mp]))
# section 18 points
pts = []
for n, l in enumerate(T18):
    m = re.match(r'^- \*\*(.+?)\*\* — (.*)$', l)
    if m:
        body = [m.group(2)]; k = n + 1
        while k < len(T18) and T18[k].startswith('  '): body.append(T18[k].strip()); k += 1
        pts.append((m.group(1), norm(' '.join(body)), s18 + n + 1))
names = [p[0] for p in pts]
print('(b) section 18 points:', len(pts), '| distinct:', len(set(names)))
# sources
def items(txt, rx):
    """Sequential split: rx has one group (the marker); accept a marker only when it is the next in sequence."""
    ms = list(re.finditer(rx, txt)); acc = []
    def nxt(x):
        if x.isdigit(): return '%0*d' % (len(x), int(x) + 1) if x.startswith('0') else str(int(x) + 1)
        return chr(ord(x) + 1)
    exp = None
    for m in ms:
        g = m.group(1)
        if exp is None or g == exp: acc.append(m); exp = nxt(g)
    out = []
    for k, m in enumerate(acc):
        end = acc[k + 1].start() if k + 1 < len(acc) else len(txt)
        out.append((m.group(1), norm(txt[m.end():end]).rstrip(';')))
    return out
src = []
t = norm(' '.join(EVB['P7-S118'][2][1:])) ; src += [('P7-S118 point %s' % a, b) for a, b in items(' ' + t, r'\s(\d{1,2})\.\s')]
t = norm(' '.join(EVB['P1-S159'][2][1:])); src += [('P1-S159 (%s)' % a, b.rstrip(';')) for a, b in items(' ' + t, r'(?:^|[;:])\s\(([a-z])\)\s')]
t = norm(' '.join(EVB['P2-S208'][2][1:])); src += [('P2-S208 point %s' % a, b) for a, b in items(' ' + t, r'\s(\d{1,2})\.\s')]
L3 = lines(PARTS[3][2]); st = next(n for n, l in enumerate(L3) if l.startswith('### 11.2'))
cur = None
for l in L3[st:]:
    if l.startswith('## ') : break
    m = re.match(r'^- (P3-AP\d\d) (.*)', l)
    if m: cur = [m.group(1), m.group(2)]; src.append(cur)
    elif cur and l.startswith('  '): cur[1] += ' ' + l.strip()
src = [tuple(x) if isinstance(x, list) else x for x in src]
for sid, lab in [('P4-S186', 'P4'), ('P4-S187', 'P4'), ('P4-S188', 'P4'), ('P5-S118', 'P5'), ('P6-S138', 'P6'), ('P6-S139', 'P6')]:
    t = norm(' '.join(EVB[sid][2][1:]))
    src += [('%s AP-%s' % (lab, a), b.rstrip(';')) for a, b in items(' ' + t, r'(?:^|[;:]|\s)\s?AP-(\d\d)\s')]
print('    source points:', len(src))
S2 = dict((p[0], p) for p in pts)
srcn = [x[0] for x in src]
print('    source points not in section 18:', [x for x in srcn if x not in S2])
print('    section 18 points not in sources:', [x for x in names if x not in srcn])
print('    duplicate names in section 18:', sorted(set(x for x in names if names.count(x) > 1)))
low = []
for a, b in src:
    if a in S2:
        r = difflib.SequenceMatcher(None, norm(b), S2[a][1]).ratio()
        if r < 0.97: low.append((r, a, S2[a][2], b, S2[a][1]))
print('    points with text similarity < 0.97:', len(low))
for r, a, ln, b, c in sorted(low):
    print('   %.3f %s L%d\n      SRC: %s\n      STU: %s' % (r, a, ln, b[:400], c[:400]))
rs = sorted((difflib.SequenceMatcher(None, norm(b), S2[a][1]).ratio(), a, S2[a][2]) for a, b in src)
print('    exactly equal:', sum(1 for a, b in src if norm(b) == S2[a][1]), '| min ratio %.4f' % rs[0][0], '| lowest five:', [('%.3f' % r, a, 'L%d' % ln) for r, a, ln in rs[:5]])
