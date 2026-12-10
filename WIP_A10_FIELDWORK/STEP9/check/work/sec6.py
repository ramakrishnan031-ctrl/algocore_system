# Compare record section 6 table with AUDIT owning-part tables 5.2.1/6.2.1/7.2.1/8.2.1 and section 2.2.
import sys, re, collections
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
A = lib.lines('AUDIT'); R = lib.rec()
def cells(l):
    s = l.strip().strip('|'); out=[]; cur=''
    i=0
    while i < len(s):
        if s[i]=='\\' and i+1<len(s) and s[i+1]=='|': cur+='\\|'; i+=2; continue
        if s[i]=='|': out.append(cur.strip()); cur=''
        else: cur+=s[i]
        i+=1
    out.append(cur.strip()); return out
own = {}
cur=None
for i,l in enumerate(A,1):
    m = re.match(r'#### (\d)\.2\.1 ', l)
    if m: cur={'5':'AE','6':'AS','7':'AL','8':'AX'}[m.group(1)]; continue
    if l.startswith('#### ') and not re.match(r'#### \d\.2\.1 ', l): cur=None
    if cur and l.startswith('| A10-AP-'):
        c = cells(l); own[c[0]] = (cur, i, c)
print('owning rows', len(own))
rec = {}
for i,l in enumerate(R,1):
    if l.startswith('| A10-AP-') and i<215:
        c=cells(l); rec[c[0]]=(i,c)
words = collections.Counter(); combos=collections.Counter()
for k in sorted(own):
    part, ln, c = own[k]
    disp = c[2] if part!='AX' else c[1]
    recc = c[-1]
    ri, rc = rec[k]
    # leading disposition words before first ':' or '(' 
    lead = re.split(r'[:(]', disp)[0]
    ws = [w.strip() for w in lead.replace('.', ';').split(';') if w.strip()]
    if rc[1] != f'{part} ({ {"AE":"5","AS":"6","AL":"7","AX":"8"}[part]}.2.1)': print('PART MISMATCH', k, rc[1], part)
    if rc[2] != recc: print('RECORD COL MISMATCH', k, '| rec:', rc[2], '| audit:', recc)
    print(k, part, ln, '|', lead[:90], '|| rec words:', rc[3])
