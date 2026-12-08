import re
from src import *
ALLSRC='\n'.join([AUD,STU,OIR,AFR,TCR,DR,SI]+list(EV.values()))
def norm(s): return re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'"))
N=norm(ALLSRC)
# also governing docs
import subprocess,glob
docs=subprocess.run(['git','-C',REPO,'ls-files','doc'],capture_output=True,text=True).stdout.split()
G=''
for d in docs:
    if d.endswith('.md') and ('/00_' in d or d.count('/')<=2):
        try: G+=open(REPO+'/'+d,encoding='utf-8').read()
        except: pass
NG=norm(G)
# drop generated tables (checked separately)
RL=RECT.split('\n')
txt='\n'.join(l for l in RL if not re.match(r'\| (?:[A-Z]{2}-\d+|A09-\d\d|IC-\d+|A\d\d) ',l))
qs=re.findall(r'"([^"\n]{3,}?)"',norm(txt))
qs+=re.findall(r'«(.*?)»',txt)
miss=[]
for q in qs:
    parts=[p.strip(' .,;') for p in re.split(r'\.\.\.|…',q) if p.strip(' .,;')]
    for p in parts:
        if norm(p) not in N:
            if norm(p) in NG: continue
            miss.append(p)
print(len(qs),'quotes; missing pieces:',len(miss))
for m in dict.fromkeys(miss): print(' -',m[:220])
