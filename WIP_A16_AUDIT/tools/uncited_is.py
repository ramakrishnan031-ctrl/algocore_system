import re,glob,sys
isr={}
for f in sorted(glob.glob('is_rows/f*.txt'),key=lambda x:int(re.search(r'f(\d+)',x).group(1))):
    for l in open(f,encoding='utf-8'):
        if l.startswith('IS-'): isr[l[:6]]=l.rstrip()
t=''.join(open(f,encoding='utf-8').read() for f in glob.glob('draft/*.md')+glob.glob('tpl/rama.txt')+glob.glob('ic/ic.txt'))
t=re.sub(r'\bA(?:0\d|1[0-3]) IS-\d+(?:\.\d+)?(?: to IS-\d+)?','',t)
c=set(re.findall(r'IS-\d{3}',t))
for m in re.finditer(r'IS-(\d{3}) to (?:IS-)?(\d{3})',t):
    c|={'IS-%03d'%i for i in range(int(m[1]),int(m[2])+1)}
u=[k for k in isr if k not in c]
print(len(isr),len(u)); print('BAD',sorted(c-set(isr)))
for k in u: print(isr[k][:330])
