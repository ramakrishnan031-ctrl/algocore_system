import subprocess,re,collections,sys
sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import EV,DR
G='/home/claude/ramakrishnan031-ctrl/trading-system-prod-snapshot'
EXC=lambda p: p=='config/accounts.csv' or '/.env' in '/'+p or p.endswith('.local.yaml') or 'token' in p.split('/')[-1] and p.endswith('.json')
files=[f for f in subprocess.run(['git','-C',G,'ls-tree','-r','--name-only','970aabf'],capture_output=True,text=True).stdout.split('\n') if f and not EXC(f)]
base=collections.Counter(f.split('/')[-1] for f in files)
S='/home/claude/a10_fieldwork/ASSEMBLY/A10_STUDY_2026-12-09.md'
def cited(text):
    out=set()
    for f in files:
        if re.search(r'(?<![\w/.-])'+re.escape(f)+r'(?![\w/-])',text): out.add(f); continue
        b=f.split('/')[-1]
        if base[b]==1 and '.' in b and re.search(r'(?<![\w/.-])'+re.escape(b)+r'(?![\w-])',text): out.add(f)
    return out
txt={k:open(EV[k]).read() for k in range(1,6)}
txt['S']=open(S).read()
allc=set()
for k,t in txt.items():
    c=cited(t); allc|=c; print(k,len(c))
inv=open(EV[6]).read()
invl={}
for m in re.finditer(r'^\| `([^`]+)` \| (\d+) \| (\d+) \| ([^|]+) \|',inv,re.M): invl[m.group(1)]=(int(m.group(2)),int(m.group(3)),m.group(4).strip())
print('inventory entries',len(invl))
print('cited in STUDY/evidence but not in inventory:',sorted(allc-set(invl)))
print('in inventory but not found cited in STUDY/evidence 1-5:',sorted(set(invl)-allc))
# paths exact and wc -l
bad=[]
for p,(n,b,parts) in invl.items():
    if p not in files: bad.append((p,'not a tracked file')); continue
    blob=subprocess.run(['git','-C',G,'show','970aabf:'+p],capture_output=True).stdout
    if blob.count(b'\n')!=n: bad.append((p,'lines',n,blob.count(b'\n')))
    if len(blob)!=b: bad.append((p,'bytes',b,len(blob)))
print('path/line/byte problems:',bad)
# parts reference: does each listed part's draft or check name the file?
W='/home/claude/a10_fieldwork/'
PT={'P1':[DR['P1'],W+'P1/A10_P1_CHECK.md'],'P2':[DR['P2'],W+'P2/A10_P2_CHECK.md'],'P3':[DR['P3'],W+'P3/A10_P3_CHECK.md'],'P3A':[DR['P3A'],W+'P3/A10_P3_CHECK.md'],'P5':[DR['P5'],W+'P5/A10_P5_CHECK.md']}
pc={k:cited(' '.join(open(x).read() for x in v)) for k,v in PT.items()}
pb=[]
for p,(n,b,parts) in invl.items():
    for q in [x.strip() for x in parts.split(',')]:
        if p not in pc[q]: pb.append((p,q))
    for q in pc:
        if p in pc[q] and q not in parts and q!='P3A': pb.append((p,'not listed',q))
print('part refs not resolving by full/unique name (may use abbreviations):',pb)
