import sys,re,glob; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *
R='/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
# reconciled owner rows
rec=[]
for t in range(1,10):
    f=glob.glob(R+f'A0{t}_*/A0{t}_RECONCILED*.md')[0]
    for l in open(f):
        if re.match(r'^\| A10 \|',l):
            ids=re.findall(r'[A-Z]{1,2}\d*-\d+[a-z]?|C36a',l.split('|')[2])
            rec+= [(f'A0{t}',i) for i in ids]; break
print('reconciled A10 owner rows:',len(rec))
# direction order
D=open('/home/claude/a10_fieldwork/A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt').read()
sec=D.split('5. INHERITED HANDOFFS')[1].split('Open Issues Register entries that name A10')[0]
dirl=[];cur=None
for l in sec.split('\n'):
    m=re.match(r'^(A0\d) -> A10',l)
    if m: cur=m.group(1); continue
    m=re.match(r'^  - (\S+) \|',l)
    if m and cur: dirl.append((cur,m.group(1)))
print('direction rows',len(dirl),'== reconciled (same order):',dirl==rec)
# map rows
E5=open(EV[5]).read().split('\n')
rows=[];lines={}
inmap=False
for n,l in enumerate(E5,1):
    if l.startswith('- P5-S054'): inmap=True; continue
    if inmap and l.strip().startswith('(corrected at check'): break
    m=re.match(r'^\s*\| (\d+) \| (\S+) \| (A0\d) \| ([^|]*)\| (.*)$',l)
    if inmap and m: rows.append((int(m.group(1)),m.group(3),m.group(2),m.group(4).strip(),m.group(5))); lines[int(m.group(1))]=n
print('map rows',len(rows),'numbers 1..140:',[r[0] for r in rows]==list(range(1,141)))
print('map (topic,ID) == direction order:',[(r[1],r[2]) for r in rows]==dirl)
# cited IDs exist
allids=set()
for k in (1,2,3,4,5):
    allids|={x for x,_ in starts(EV[k])}
bad=[]
for r in rows:
    for c in set(re.findall(r'P\dA?-[SM]\d+',r[4])):
        if c not in allids: bad.append((r[0],c))
    # expand ranges like P3A-S013 to P3A-S019 / P1-S087 to P1-S091 fine (endpoints checked)
print('cited IDs not found:',bad)
# shorthand IDs like "S079" without prefix
sh=[(r[0],x) for r in rows for x in re.findall(r'(?<![-\w])S\d{3}\b',r[4])]
print('bare S-refs:',sh)
# rows without any A10 statement citation
noc=[(r[0],r[2],r[3]) for r in rows if not re.search(r'P\dA?-[SM]\d+',r[4])]
print('rows citing no statement ID:',noc)
import json; json.dump({'rows':rows,'lines':lines},open('/home/claude/a10_fieldwork/ASSEMBLY/checkwork/maprows.json','w'))
