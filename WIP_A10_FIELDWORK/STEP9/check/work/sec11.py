import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
A = lib.lines('AUDIT'); R = lib.rec(); O = lib.lines('OIR'); B = lib.blocks()
# AUDIT 11 lines
h11 = {}
for i in range(2222, 2308):
    m = re.match(r'- \*\*((?:AE|AS|AL|AX)-\d+)\*\* — (.*?) — (.*)$', A[i])
    if m: h11[m.group(1)] = (i+1, m.group(2), m.group(3))
print('AUDIT 11 entries', len(h11))
# OIR summary rows
oir = {}
for l in O[5912:5956]:
    m = re.match(r'\| (A10-\d+) \| ((?:AE|AS|AL|AX)-\d+) \(.*?batch-(\d)( item (\d+))?\)', l)
    if m: oir[m.group(2)] = (m.group(1), m.group(3), m.group(5))
def strip_markers(s):
    s = re.sub(r' \(POINT FOR CLAUDE, resolved at Claude\'s independent check, section 15\.2[^)]*\)', '', s)
    s = re.sub(r' \(CONFLICT, resolved at Claude\'s independent check, section 15\.2[^)]*\)', '', s)
    return s.strip()
n=0
for i,l in enumerate(R,1):
    m = re.match(r'\| ((?:AE|AS|AL|AX)-\d+) \| (.*?) \| (.*) \| (\d), (\d) \((A10-\d+)\) \|$', l)
    if not m or i < 330 or i > 395: continue
    n+=1
    rid, res, title, b, it, ent = m.groups()
    ln, hres, htitle = h11[rid]
    if strip_markers(hres) != res: print(i, rid, 'RESULT DIFF\n   rec:', res, '\n   aud:', strip_markers(hres), '\n   raw:', hres)
    btitle = re.match(r'##### \S+ — (.*)$', A[B[rid][0]-1]).group(1)
    t = title
    if t.endswith(' (…)'):
        if not btitle.startswith(t[:-4]): print(i, rid, 'TITLE PREFIX DIFF')
        if not htitle.startswith(t[:-4]): print(i, rid, 'TITLE vs 11 DIFF')
    elif t != btitle and t != htitle: print(i, rid, 'TITLE DIFF', '\n  ', t, '\n  ', btitle)
    oe = oir.get(rid)
    if oe != (ent, b, it): print(i, rid, 'BATCH DIFF', oe, (ent,b,it))
print('rows checked', n)
