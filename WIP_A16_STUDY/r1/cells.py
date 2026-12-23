"""cells.py: the 30 cells of F-A03 against the present ones; for each added range the places in DG, HB, OF where it is cited"""
import re,glob
W='/home/user/a16_work/study/'
t=open('/home/user/a16_work/final/a/A16_STUDY_FINAL_CHECK_A_2026-12-23.txt',encoding='utf-8').read()
l=[x for x in t.split('\n') if x.startswith('F-A03')][0]
C=re.findall(r'([\w./-]+\.py|deploy/logrotate/trading-system):? "((?:L[\d-]+(?:, )?)+)"',l)
print(len(C)); si=open(glob.glob(W+'ev/A16_SOURCE*')[0],encoding='utf-8').read()
ev=[(k,open(glob.glob(W+'ev/A16_'+g+'*')[0],encoding='utf-8').read().split('\n')) for k,g in(('DG','DECL'),('HB','GUARDS'),('OF','OFFICER'))]
P=lambda s:[(int(a),int(b or a)) for a,b in re.findall(r'L(\d+)(?:-(\d+))?',s)]
out={}
for f,c in C:
    p=f if '/' in f else 'scripts/'+f
    r=[x for x in si.split('\n') if x.startswith(f'| `{p}` |')]; assert len(r)==1,(p,len(r)); cur=r[0].split(' | ')[4]
    out[p]=P(c); new=[x for x in P(c) if x not in P(cur)]
    print('##',p,'| now',cur,'| new',c)
    for a,b in new:
        for k,L in ev:
            for i,s in enumerate(L,1):
                for m in re.finditer(r'(?<![A-Z]{3} )L(\d+)(?:-(\d+))?',s):
                    x,y=int(m.group(1)),int(m.group(2) or m.group(1))
                    if a<=x and y<=b and (p.split('/')[-1][:-3] in s): print('   ',(a,b),k,s[:12].strip('- |'),s[max(0,m.start()-70):m.end()+3])
import json; json.dump(out,open(W+'r1/cells.json','w'))
