# rep.py EDITS.txt : blocks "@@ file" / "<<<" old "===" new ">>>"; each old must occur exactly once
import sys,re
t=open(sys.argv[1],encoding='utf8').read(); cur=None; bad=0; n=0; buf={}
for m in re.finditer(r'^@@ ([^\n]+)$|^<<<\n(.*?)\n===\n(.*?)\n?>>>$',t,re.M|re.S):
    if m.group(1): cur=m.group(1).strip(); buf.setdefault(cur,open(cur,encoding='utf8').read()); continue
    o,nw=m.group(2),m.group(3); c=buf[cur].count(o)
    if c!=1: print('BAD',c,cur,repr(o[:110])); bad+=1; continue
    buf[cur]=buf[cur].replace(o,nw); n+=1
if bad and '--force' not in sys.argv: print('nothing written',n,'ok',bad,'bad'); sys.exit(1)
for f,s in buf.items(): open(f,'w',encoding='utf8').write(s)
print('done',n,bad)
