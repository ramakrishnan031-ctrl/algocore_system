# For each bullet in record sections 4.1-4.8: statement IDs cited outside [refined: ...] notes must appear in the STUDY section named.
import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
S = lib.lines('STUDY'); R = lib.rec()
# STUDY sections by number
sec = {}; cur=None
for l in S:
    m = re.match(r'## (\d+)\. ', l)
    if m: cur = m.group(1)
    if cur: sec.setdefault(cur, []).append(l)
idre = re.compile(r'\bP(?:1|2|3|3A|5)-[SM]\d{2,3}\b|\bINV-S\d+\b')
def expand(text):
    ids=set(idre.findall(text))
    for a,b in re.findall(r'\b(P(?:1|2|3|3A|5)-S\d{3}) to (P(?:1|2|3|3A|5)-S\d{3})\b', text):
        p=a.rsplit('-S',1)[0]; x=int(a[-3:]); y=int(b[-3:])
        ids |= {f'{p}-S{n:03d}' for n in range(x,y+1)}
    return ids
cur=None; studysec=None
for i,l in enumerate(R,1):
    m = re.match(r'### 4\.(\d) .*\(STUDY (\d+);', l)
    if m: studysec=m.group(2); continue
    if l.startswith('## 5.'): break
    if studysec and l.startswith('- '):
        body = re.sub(r'\[refined:.*?\]', '', l)
        ids = expand(body)
        sids = expand('\n'.join(sec[studysec]))
        missing = sorted(ids - sids)
        if missing: print(i, 'STUDY', studysec, 'not citing:', missing)
