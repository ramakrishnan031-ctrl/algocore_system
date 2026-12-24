# chk_lines.py OUTFILE CLONE : every "SHORT Lnnn[-nnn][, Lnnn...]" stands inside the named file
import re,sys
t=open(sys.argv[1],encoding='utf-8').read(); C=sys.argv[2]
sn=dict(re.findall(r'\b([A-Z][A-Z0-9]{1,4}) `([^`]+)`',t[t.index('- Short names are'):t.index('### 1.8')]))
sn['M18']='docs/web_claude/01_module_instructions/module_18_kill_switch.txt'
n=bad=0; ln={}
for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,4}) (L\d+(?:-\d+)?(?:(?:, | and |; )L\d+(?:-\d+)?)*)',t):
    f=sn.get(m.group(1))
    if not f:
        if m.group(1) not in ('AUDIT',): print('NO SHORT NAME',m.group(0)[:60]); 
        continue
    if f not in ln: ln[f]=len(open(C+'/'+f,encoding='utf-8',errors='replace').read().split('\n'))
    for x in re.findall(r'\d+',m.group(2)):
        n+=1
        if int(x)>ln[f]: bad+=1; print('OUT OF RANGE',m.group(0),ln[f])
    for a,b in re.findall(r'L(\d+)-(\d+)',m.group(2)):
        if int(b)<int(a): bad+=1; print('ORDER',m.group(0))
print('LINE NUMBERS',n,'BAD',bad,'FILES',len(ln))
