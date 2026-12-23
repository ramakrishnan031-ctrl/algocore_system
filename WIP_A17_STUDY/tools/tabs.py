"""tabs.py FILES: every table row has the same number of columns as its header."""
import sys,re
bad=0;n=0
for f in sys.argv[1:]:
    h=None
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        if l.lstrip().startswith('|'):
            c=len(re.findall(r'(?<!\\)\|',re.sub(r'`[^`]*`',lambda m:m.group(0).replace('|','x'),l)))
            if h is None: h=c
            n+=1
            if c!=h: bad+=1; print(f.split('/')[-1],i,c,h,l[:100])
        else: h=None
print('ROWS',n,'BAD',bad)
