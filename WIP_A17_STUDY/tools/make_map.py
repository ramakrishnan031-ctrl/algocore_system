import re
R='/home/user/a17/'
def rd(p): return open(R+p,encoding='utf-8').read().split('\n')
def sh(s,n): 
    s=' '.join(s.split()); return s if len(s)<=n else s[:n-3].rstrip()+'...'
out=[];tot={}
r2={};r3={}
F1=[];F2=[];F3=[]
for x in 'abc':
    X=x.upper()
    a=rd(f'check/{x}/A17_STUDY_CHECK_FINDINGS_{X}_2026-12-23.txt'); b=rd(f'check2/{x}/A17_STUDY_CHECK_ROUND_2_{X}_2026-12-24.txt'); c=rd(f'check3/{x}/A17_STUDY_CHECK_ROUND_3_{X}_2026-12-24.txt'); d=rd(f'check4/{x}/A17_STUDY_CHECK_ROUND_4_{X}_2026-12-24.txt')
    v={};pts={};v3={}
    for l in b:
        p=[q.strip() for q in l.split(' | ')]
        if re.match(r'^[ABC]-\d{3}$',p[0]) and p[1] in('FULL','PART','MISSING'): v[p[0]]=(p[1],l)
        if re.match(r'^R2-[ABC]\d\d$',p[0]) and p[1] in('REQUIRED','MINOR'): pts[p[0]]=(p[1],p[2],l)
    for l in c:
        p=[q.strip() for q in l.split(' | ')]
        if re.match(r'^R2-[ABC]\d\d$',p[0]) and p[1] in('YES','NO'): v3[p[0]]=(p[1],l)
    n=0
    for l in a:
        p=[q.strip() for q in l.split(' | ')]
        if re.match(r'^[ABC]-\d{3}$',p[0]) and p[1] in('REQUIRED','MINOR'):
            n+=1; i=p[0]; st,ln=v[i]
            f=sorted(set(re.findall(r'R2-[ABC]\d\d',ln))|{k for k,q in pts.items() if i in q[1]})
            F1.append((i,p[1],sh(p[2],70),st,' '.join(f) or '-')); 
            tot[(X,st)]=tot.get((X,st),0)+1
            if st!='FULL' and not f: print('NOPOINT',i,ln[-300:])
    for k,q in sorted(pts.items()): F2.append((k,q[0],sh(q[1],80),v3[k][0]+(' (R3-A01)' if v3[k][0]=='NO' else '')))
    for l in c:
        p=[q.strip() for q in l.split(' | ')]
        if re.match(r'^R3-[ABC]\d\d$',p[0]) and p[1] in('REQUIRED','MINOR'):
            y=[m for m in d if re.match(p[0]+r'\b',m) or re.match(r'^- \**'+p[0],m)]
            F3.append((p[0],p[1],sh(p[2],80),y[0][:60] if y else '?'))
print(len(F1),len(F2),len(F3),tot)
for f in F3: print(f)
import json; json.dump([F1,F2,F3],open(R+'pkg/map.json','w'))
