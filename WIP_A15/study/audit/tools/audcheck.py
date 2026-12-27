"""Checks of the assembled AUDIT: quoted words exist in the baseline or its commit messages; named records of closed topics exist; line ranges fit; STUDY statements exist."""
import re,glob,subprocess,os,sys
sys.path[:0]=['/home/user/a15/study/audit/tools']; os.chdir('/home/user/a15/study/audit')
import funcs
R='/home/user/a15/plain/'; t=open('out/A15_AUDIT_2026-12-27.md',encoding='utf-8').read()
rd=lambda p:open(p,encoding='utf-8',errors='replace').read()
nz=lambda s:re.sub(r'[\s#*"\'`>_|\\-]+','',s.replace('…','')).lower()
# 1 quotes
allt=[]
for d,_,fs in os.walk(R):
    if '.git' in d: continue
    for f in fs:
        if re.search(r'\.(py|yaml|yml|md|sh|sql|txt|service|cron|toml|cfg|j2)$',f): allt.append(rd(os.path.join(d,f)))
msgs=subprocess.run(['git','--git-dir=/home/user/a15/hist/snap.git','log','970aabf3c78d777d9d34549e021f7c8e756c7bdb','--format=%B%n'],capture_output=True,text=True).stdout
big=nz('\n'.join(allt)+msgs); n=0
body=t[t.index('## 4. Unit 1'):t.index('## 18. ')]
for q in sorted(set(re.findall(r'"([^"\n]+)"',body))):
    for p in re.split(r'\s*\.\.\.\s*',q):
        n+=1
        if nz(p) not in big: print('QUOTE NOT FOUND:',p)
print('quotes in the AUDIT',n)
# 2 closed records
TD=glob.glob('/home/user/algocore_system/doc/02*/T*/')[0]; A={}
for d in sorted(glob.glob(TD+'A*')): A[os.path.basename(d)[:3]]='\n'.join(rd(f) for f in glob.glob(d+'/**/*.md',recursive=True))
oir=rd(glob.glob('/home/user/algocore_system/doc/00*/04*/OPEN_ISSUES*')[0]) if glob.glob('/home/user/algocore_system/doc/00*/04*/OPEN_ISSUES*') else ''
def exp(s):
    o=[]
    for m in re.finditer(r'\b(A(?:0[1-9]|1[0-46-9]|20)) ((?:[A-Z]{1,3}(?:-Q)?-?\d+[a-z]?)(?:(?:, | and )(?!A\d\d)(?:[A-Z]{1,3}-?\d+[a-z]?)\b(?!-\d))*)',s):
        for i in re.split(r', | and ',m.group(2)): o.append((m.group(1),i))
    return o
c=set(exp(t)); own=re.compile(r'^(LG|EV|TL|CC|HP|MD|XR|SM|TW|XU)-\d\d$'); bad=[]
for a,i in sorted(c):
    if not re.search(r'(?<![A-Za-z0-9])%s(?!\d)'%re.escape(i),A.get(a,'')): bad.append((a,i))
print('records of closed topics named',len(c),'NOT FOUND',bad)
print(sorted(x for x in c if own.match(x[1])))
for i in sorted(set(re.findall(r'\bA\d\d-(?:Q-)?\d\d\b',t))): print(i, 'ok' if (i in oir or any(i in v for v in A.values())) else 'NOT FOUND',end='; ')
print()
# 3 lines
ln={}
def nl(p):
    if p not in ln:
        f=R+p; ln[p]=rd(f).count('\n')+1 if os.path.isfile(f) else None
    return ln[p]
cur=None;k=0
short={os.path.basename(p):p for p in []}
for l in body.splitlines():
    cur=None
    for m in re.finditer(r'\b([A-Z]{3,4})\b(?= L\d| \()|`([^`\s]+\.(?:py|sh|yaml|sql|service|txt|cron|md))`|\bL(\d+)(?:-L?(\d+))?|(A\d\d AUDIT|AUDIT)',l):
        if m.group(1): cur=funcs.SN.get(m.group(1),cur)
        elif m.group(2):
            cur=m.group(2)
            if not os.path.isfile(R+cur):
                g=[os.path.relpath(x,R) for x in glob.glob(R+'**/'+os.path.basename(cur),recursive=True)]
                cur=g[0] if len(g)==1 else None
                if len(g)!=1 and '/' in m.group(2): print('PATH?',m.group(2),len(g))
        elif m.group(5): cur=None
        elif m.group(3) and cur:
            k+=1; b=int(m.group(4) or m.group(3)); 
            if nl(cur) and (b>nl(cur) or int(m.group(3))>b): print('LINE OUT OF RANGE',cur,m.group(0),nl(cur))
print('line ranges',k)
# 4 STUDY
S='\n'.join(rd(f) for f in glob.glob(TD+'A15*/**/*.md',recursive=True))
ss=set(re.findall(r'\b(?:CL|SP|CT|DB|DP|RP|FI|PI)-[SPU]\d{3}\b',t)); print('STUDY ids',len(ss),'NOT FOUND',[x for x in ss if x not in S])
