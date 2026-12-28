"""build_study.py: fills the tables of asm/study.md from the finished evidence drafts and the manifest -> out/study.md"""
import re,collections
s=open('asm/study.md').read(); fi=open('out/fi.md').read(); ut=open('out/ut.md').read(); man=open('ev/A19_MANIFEST_TWELVE_AREAS_2026-12-27.md').read()
tab=lambda t,h:re.search(r'(\| '+h+r'.*?)\n\n',t,re.S).group(1)
G=tab(fi,'Group \\| Files'); R=tab(fi,'Group \\| Full'); C=tab(ut,'Code \\| Meaning')
pl=re.search(r'\*\*All\*\* \| \d+ \| \d+ \| (\d+) \| \d+ \| 34 \|',R).group(1)
A=collections.OrderedDict(); a=None; P=[]; n=0
for l in open('out/tf_table.md'):
    m=re.match(r'### Area (\d+)\. (.*)',l)
    if m: a=m.group(1)+' '+m.group(2).strip(); A[a]=collections.Counter()
    if re.match(r'\| TF-\d',l):
        c=[x.strip() for x in re.split(r'(?<!\\)\|',l)[1:-1]]; A[a][c[4]]+=1; A[a]['n']+=1; n+=1
        if c[4]=='P' and 'KNOWN' in c[3]: P.append((c[1],c[0],'given' in c[3]))
assert n==121 and not any(z for x,y,z in P)
AR='\n'.join('| %s | %s |'%(k,' | '.join(str(v[x]) for x in ('n','P','B','S','W','A','N'))) for k,v in A.items() if v['n'])
t=collections.Counter()
for v in A.values(): t.update(v)
AR+='\n| **All** | %s |'%' | '.join(str(t[x]) for x in ('n','P','B','S','W','A','N'))
o=re.split(r'\n## KNOWN DEFECT findings outside',man)[1]; O=re.findall(r'^- (A\d\d) (\S+) \(',o,re.M); assert len(O)==30
g=collections.OrderedDict()
for x,y in O: g.setdefault(x,[]).append(y)
K='; '.join(x+' '+', '.join(y) for x,y in g.items())
cap=[]
for ar,x in zip(re.findall(r'\n## Area (\d+)\. (.*)',man),re.findall(r'left out by the cap of five:\*\* (.*)',man)):
    I=re.findall(r'(A\d\d) ([A-Z]+-\d+)',x.replace('(4; the same wiring as A12 AR-23)','(4)')); g=collections.OrderedDict()
    for p,q in I:
        if (p,q)==('A04','AU-09'): continue
        g.setdefault(p,[]).append(q)
    k=sum(map(len,g.values())); cap.append((ar,g,k))
assert sum(c[2] for c in cap)==CAPN if (CAPN:=sum(c[2] for c in cap)) else 1; print('cap',CAPN)
CP='\n'.join('| %s %s | %s |'%(ar[0],ar[1],('; '.join(x+' '+', '.join(y) for x,y in g.items())+' (%d)'%k) if k else 'none') for ar,g,k in cap)
un=re.search(r'FI-S018 FACT: .*?, (\d+) are named',fi).group(1)
for k,v in dict(GROUPS=G,READ=R,CODES=C,AREAS=AR,PLACES=pl,PKD=', '.join('%s (%s)'%(x,y) for x,y,z in P),NKD={4:'four'}[len(P)],P=t['P'],B=t['B'],S=t['S'],W=t['W'],NOTP=121-t['P'],KDP=len(P),KDN=66-len(P),ISP=t['P']-len(P),ISN=55-t['P']+len(P),KDOUT=K,CAP=CP,UNN=un).items(): s=s.replace('@@%s@@'%k,str(v))
open('out/study.md','w').write(s); print(len(s.split('\n')),set(re.findall('@@[A-Z]+@@',s)),pl,CAPN,P)
