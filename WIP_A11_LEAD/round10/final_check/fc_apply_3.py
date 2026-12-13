import sys, re; sys.path.insert(0, '/home/user/a11_lead/round10/final_check')
from fc_lib import *
DROP = {218:['P7-S106'], 220:['P3-S094'], 230:['P3-S034'], 231:['P3-S016','P7-S034'], 232:['P3-S016'], 245:['P3-S066'],
        249:['P3-S008'], 257:['P4-S150','P7-S106'], 264:['P4-S143'], 305:['P6-S136'], 307:['P6-S132','P6-S138'],
        310:['P6-S136'], 314:['P6-S138'], 316:['P7-S034'], 322:['P7-S099'], 325:['P5-S023'], 337:['P5-S007','P7-S055']}
assert sum(len(v) for v in DROP.values()) == 21
# map ID -> STUDY sections (direct citation or range "Pn-Sxxx to Pn-Syyy")
st = rd('STUDY').split('\n'); sec = None; m = {}
def add(i, s): m.setdefault(i, set()).add(s)
for l in st:
    h = re.match(r'#{2,3} (\d+(?:\.\d+)?)', l)
    if h: sec = h.group(1); continue
    if sec is None: continue
    for a, b, c in re.findall(r'(P\d)-S(\d{3}) to P\d-S(\d{3})', l):
        for n in range(int(b), int(c) + 1): add(f'{a}-S{n:03d}', sec)
    for i in re.findall(r'P\d-[SM]\d{2,3}', l): add(i, sec)
inv = rd('INV').split('\n'); report = []
for ln, ids in DROP.items():
    row = inv[ln - 1]; cells = row.split(' | ')
    assert cells[0].startswith('| ') and len(cells) == 6, (ln, row[:80])
    stm = cells[4].split(', ')
    for i in ids: assert i in stm, (ln, i); stm.remove(i)
    secs = cells[5].rstrip(' |').split(', ')
    keep_support = set().union(*[m.get(i, set()) for i in stm])
    drop_support = set().union(*[m.get(i, set()) for i in ids])
    removed = [s for s in secs if s not in keep_support and s in drop_support]
    secs2 = [s for s in secs if s not in removed]
    cells[4] = ', '.join(stm); cells[5] = ', '.join(secs2) + ' |'
    inv[ln - 1] = ' | '.join(cells)
    report.append(f'L{ln} {cells[2]}: dropped {ids}; sections removed {removed}')
wr('INV', '\n'.join(inv))
print('\n'.join(report))
