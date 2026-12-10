import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
R = lib.rec(); E = lib.oir_entries(); F = lib.lines('AFR'); O = lib.lines('OIR')
bp = {}
for i in range(1776, 1845):
    m = re.match(r'Batch (\d) of A10', F[i])
    if m: bp[m.group(1)] = (i+1, F[i])
print('AFR batch paragraphs', {k:v[0] for k,v in bp.items()})
rng = {'1':(1,6),'2':(7,11),'3':(12,16),'4':(17,22),'5':(23,27),'6':(28,31),'7':(32,35),'8':(36,41)}
for i,l in enumerate(R,1):
    m = re.match(r'  - \*\*Batch (\d), ', l)
    if not m: continue
    b = m.group(1); qs = l.split('"')[1::2]
    ents = [f'A10-{n:02d}' for n in range(rng[b][0], rng[b][1]+1)]
    for q in qs:
        inafr = q in bp[b][1]
        inoir = [e for e in ents if any(q in v[1] for k,v in E[e].items() if k!='_head')]
        intcr = q in lib.src('TCR')
        if not inafr: print(i, 'batch', b, 'NOT IN AFR PARAGRAPH:', repr(q[:80]), 'OIR:', inoir[:3], 'TCR', intcr)
# lines 507-511, 523, 529-533
for i in list(range(505,512))+[523]+list(range(529,535)):
    l = R[i-1]; qs = l.split('"')[1::2]
    for q in qs:
        where = []
        for b,(ln,t) in bp.items():
            if q in t: where.append('AFRb'+b)
        if q in '\n'.join(O[5906:5912]): where.append('OIR-disc')
        if q in '\n'.join(F[1766:1778]): where.append('AFR-head')
        if not where: where=['elsewhere']
        print(i, repr(q[:60]), where)
