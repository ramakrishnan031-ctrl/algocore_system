import sys,re; sys.path.insert(0,'/home/claude/a10_fieldwork/ASSEMBLY/checkwork')
from ids import *; from text import blocks, norm
S=open('/home/claude/a10_fieldwork/ASSEMBLY/A10_STUDY_2026-12-09.md').read().split('\n')
B={}
for k in (1,2,3,4,5): B.update(blocks(EV[k],True))
W=int(sys.argv[-1]) if sys.argv[-1].startswith('w') is False and len(sys.argv)>2 and sys.argv[-2]=='-w' else 600
args=[a for a in sys.argv[1:]]
width=600
if '-w' in args: i=args.index('-w'); width=int(args[i+1]); args=args[:i]+args[i+2:]
for a in args:
    if re.match(r'^\d+$',a):
        l=S[int(a)-1]; print('#### L'+a+':',l)
        ids=re.findall(r'P\dA?-[SM]\d+',l)
        for x,y in re.findall(r'(P\dA?-S\d+) to (?:P\dA?-)?(S\d+)',l):
            pre=x.split('-')[0]
            ids+= [f'{pre}-S{i:03d}' for i in range(int(x.split('-S')[1]),int(y[1:])+1)]
        seen=[]
        for i in ids:
            if i in seen: continue
            seen.append(i); print('   ['+i+']',norm(B.get(i,['MISSING']),True)[:width])
    else:
        print('   ['+a+']',norm(B.get(a,['MISSING']),True)[:width])
