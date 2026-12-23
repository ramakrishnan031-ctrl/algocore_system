# mk_map.py : findings map and joined helper reports from the helpers' own files
import re
W='/home/user/a16_work/'; P='/mnt/project-files/a16/audit_package/'
R1={x:open(f'{W}final_au/{x.lower()}/A16_AUDIT_FINAL_CHECK_{x}_2026-12-23.txt',encoding='utf-8').read() for x in 'ABC'}
CH={x:open(f'{W}check_au/{x.lower()}/A16_AUDIT_CHECK_FINDINGS_{x}_2026-12-23.txt',encoding='utf-8').read() for x in 'ABC'}
RN={(n,x):open(f'{W}final_au/r{n}/{x.lower()}/A16_AUDIT_FINAL_CHECK_ROUND_{n}_{x}_2026-12-23.txt',encoding='utf-8').read() for n in (2,3,4) for x in 'ABC'}
N={'A':47,'B':56,'C':47}
LATER={'A-005':'F-A04, G-A01, H-A01; round 4','A-014':'F-A17; round 2','A-024':'F-A02 (round 2); an older part of the same sentence: G-A02, H-A02; round 4','A-027':'F-A03; round 2','A-033':'F-A05; round 2','A-036':'F-A01; round 2','A-037':'F-A18; round 2','A-043':'F-A09; round 2','B-015':'F-B07, G-B02; round 3','B-018':'F-B02, F-B04; round 2','B-026':'F-B01, F-B11, G-B01 (round 3), H-A03; round 4','B-048':'F-B03; round 2','C-003':'F-C01, G-C02; round 3','C-004':'F-C05; round 2','C-012':'F-C06; round 2','C-029':'F-C02; round 2','C-035':'F-C04; round 2','C-037':'F-C03 (round 2), F-C07, G-C03; round 3'}
def line(t,i):
    m=re.search(r'^'+i+r' \| .*$',t,re.M); assert m,i; return [z.strip() for z in m.group(0).split(' | ')]
def cut(s,n):
    return s if len(s)<=n else s[:s.rfind(' ',0,n)]+' (...)'
out=[]; conf=op=req=mi=0
for x in 'ABC':
    for k in range(1,N[x]+1):
        i=f'{x}-{k:03d}'; c=line(CH[x],i); f=line(R1[x],i)
        assert c[1] in('REQUIRED','MINOR'),i; assert f[1] in('CONFIRMED','OPEN'),i
        req+=c[1]=='REQUIRED'; mi+=c[1]=='MINOR'
        if f[1]=='CONFIRMED': conf+=1; r='confirmed in round 1'; assert i not in LATER
        else: op+=1; r='left open in round 1; closed by '+LATER[i]
        out.append(f'{i} | {c[1]} | {cut(c[2],110)} | {r} | {cut(f[2],230)}')
assert (conf,op,req,mi)==(132,18,110,40),(conf,op,req,mi)
def fnd(t,p):
    d={}
    for m in re.finditer(r'^\**('+p+r'-[ABC]\d\d)\** \| (REQUIRED|MINOR) \| (.*)$',t,re.M): d.setdefault(m.group(1),(m.group(2),m.group(3).split(' | ')))
    return d
NEXT={'F-A04':'G-A01','G-A01':'H-A01','G-A02':'H-A02, H-B01, H-B02','F-B01':'G-B01, G-C01','F-B05':'G-B01, G-C01','F-B07':'G-B02','F-C01':'G-C02','F-C07':'G-C03'}
sec=[]; tot=[]; seen=set()
for p,src,n in (('F',R1,1),('G',{x:RN[2,x] for x in 'ABC'},2),('H',{x:RN[3,x] for x in 'ABC'},3)):
    a=b=0
    for x in 'ABC':
        d=fnd(src[x],p)
        for i in sorted(d):
            k,f=d[i]; a+=k=='REQUIRED'; b+=k=='MINOR'
            if len(f)<2:
                q=re.search(re.escape(f[0])+r'\n(.*?)(?=\n[FGH]-[ABC]\d\d \||\nPART |\Z)',src[x],re.S); w=' '.join(q.group(1).split())
                w=re.sub(r'^(What is wrong:?|Wrong:?)\s*','',w); f=f+[w]
            st=''
            for m in range(n+1,5):
                q=re.search(r'^'+i+r' \| (CONFIRMED|OPEN|yes, yes, yes, yes)[^|]*\|',RN[m,x],re.M)
                if q: st+=f'round {m}: '+('open' if q.group(1)=='OPEN' else 'confirmed')+'; '
            if ': open' in st:
                assert i in NEXT,i; seen.add(i); st=st.replace(': open',': open, the rest is '+NEXT[i])
            assert st,i
            sec.append(f'{i} | {k} | {cut(f[0],150)} | {cut(f[1],260)} | {st.rstrip("; ")}')
    tot.append((p,a,b))
assert seen==set(NEXT),(seen^set(NEXT))
print(conf,op,req,mi,tot)
head=f"""A16 AUDIT: where each finding of the independent check stands, and how the last rounds ended
Date: 23-Dec-2026. Working record for the review; not for main (D-17).

HOW IT WAS MADE
- Check: helpers A, B and C reported 150 findings on the assembled AUDIT ({req} REQUIRED, {mi} MINOR). Claude opened the evidence of each and
  corrected the text.
- Last round 1: the same helper letter read each finding to its end and compared it with the corrected text at every place (present,
  complete, supported, no contradiction): {conf} confirmed, {op} open. The column "places" is the helper's own (AU, AUDIT, IF, IS-file or a
  record ID; line numbers are those of the text of round 1).
- 39 further points came out of round 1 (F-), 7 out of round 2 (G-), 5 out of round 3 (H-); round 4 left none. Many of them correct words that a
  helper had proposed itself. A script joined this file from the helpers' files; it judged nothing.

PART 1: THE 150 FINDINGS
Fields: finding | grade | record or section | result | places read by the helper
"""
m2="""
PART 2: THE 51 POINTS OF ROUNDS 1 TO 3
Fields: point | grade | place | what was wrong (shortened) | how the later rounds read it
Claude's own choices where a proposal was not taken word for word: F-B04 (way 2 of two that the helper gave: the result stays, with its
reason); F-A16, F-B10, F-C09 (section 13.2 without numbers of findings, the slips in the review request); H-A02, H-B01, H-B02 (the list of who
speaks next in SD-06 is struck instead of completed); H-A01 ("at most by the watchdog"). The helpers confirmed each choice in round 4 or 2.
"""
open(P+'A16_AUDIT_FINDINGS_MAP_2026-12-23.txt','w',encoding='utf-8').write(head+'\n'.join(out)+'\n'+m2+'\n'.join(sec)+'\nEND\n')
for x in 'ABC':
    b=f"""A16 AUDIT: REPORTS OF HELPER {x}, JOINED (the check of the assembled AUDIT and the four last rounds)
Working material on the temporary branch wip/a16-audit-check-{x.lower()}; not for main (D-17). Each part is the helper's file, unchanged.
"""
    parts=[('PART 1 OF 5: THE CHECK',CH[x]),('PART 2 OF 5: LAST ROUND 1',R1[x])]+[(f'PART {n+1} OF 5: LAST ROUND {n}',RN[n,x]) for n in (2,3,4)]
    for h,t in parts: b+='\n'+'='*100+'\n'+h+'\n'+'='*100+'\n'+t.rstrip('\n')+'\n'
    open(P+f'A16_AUDIT_CHECK_REPORT_HELPER_{x}_2026-12-23.txt','w',encoding='utf-8').write(b)
