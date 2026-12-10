# Verify section 18.3: each parenthesis + consideration verbatim in the OIR entry's Resolution; consideration identical in AFR bullet.
import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
R = lib.rec(); E = lib.oir_entries(); F = lib.lines('AFR')
afr_bul = {}
for i in range(1778, 1845):
    m = re.match(r'- \*\*((?:AE|AS|AL|AX)-\d+)\b', F[i])
    if m: afr_bul[m.group(1)] = (i+1, F[i])
print('AFR bullets', len(afr_bul))
n=0
for i,l in enumerate(R,1):
    m = re.match(r'- \*\*(A10-\d+) \(((?:AE|AS|AL|AX)-\d+); batch (\d), item (\d)(; a question only)?\)\.\*\* \((.*?)\): "(.*)"$', l)
    if not m: continue
    n+=1
    ent, rid, b, it, qo, par, cons = m.groups()
    res = E[ent]['Resolution'][1]
    full = f'({par}): "{cons}"'
    ok_oir = full in res
    ok_cons_oir = f'"{cons}"' in res
    if rid in afr_bul:
        ok_afr = f'"{cons}"' in afr_bul[rid][1]
    else: ok_afr = None
    # check OIR summary/heading batch/item
    head = E[ent]['_head'][1]
    hb = re.search(r'Batch (\d), item (\d)', head)
    ok_bi = hb and hb.groups()==(b,it) and rid in head
    if not (ok_oir and ok_cons_oir and ok_afr in (True,None) and ok_bi):
        print(i, ent, rid, 'oir-full', ok_oir, 'oir-cons', ok_cons_oir, 'afr', ok_afr, 'batch/item', ok_bi, head[:90])
print('bullets checked', n)
print('--- what follows each quoted consideration in the OIR Resolution and in the AFR bullet ---')
for i,l in enumerate(R,1):
    m = re.match(r'- \*\*(A10-\d+) \(((?:AE|AS|AL|AX)-\d+); batch (\d), item (\d)(; a question only)?\)\.\*\* \((.*?)\): "(.*)"$', l)
    if not m: continue
    ent, rid, b, it, qo, par, cons = m.groups()
    res = E[ent]['Resolution'][1]; full = f'({par}): "{cons}"'
    j = res.index(full)+len(full)
    a = afr_bul.get(rid,(0,''))[1]; k = a.find(f'"{cons}"')
    print(ent, '| OIR next:', repr(res[j:j+45]), '| AFR next:', repr(a[k+len(cons)+2:k+len(cons)+47]) if k>=0 else '-')
