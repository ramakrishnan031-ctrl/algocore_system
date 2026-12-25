#!/usr/bin/env python3
"""Quotes in the drafts: each "..." must stand in a tracked legacy or project text file (whitespace, comment marks, markdown and case of the first letter normalised)."""
import re,sys,subprocess,pathlib
drafts,legacy,proj=sys.argv[1:4]; extra=sys.argv[4] if len(sys.argv)>4 else None
def norm(s):
    s=re.sub(r'[*`_"\'“”‘’⛔⚠️⭐]','',s); s=s.replace('—','-').replace('–','-').replace('--','-').replace('→','->')
    s=re.sub(r'(?m)^\s*(#|>|\|)+','',s); s=re.sub(r'\s+',' ',s); return s.lower().strip()
def files(r):
    if (pathlib.Path(r)/'.git').exists(): out=subprocess.run(['git','-C',r,'ls-files','-z'],capture_output=True).stdout.decode().split('\0')
    else: out=[str(x.relative_to(r)) for x in pathlib.Path(r).rglob('*') if x.is_file()]
    bad=re.compile(r'(^|/)\.env|\.local\.yaml$|token[^/]*\.json$|config/accounts\.csv$|step2_cleanup_env_files')
    for f in out:
        if f and not bad.search(f) and ('hooks/' in f or 'security/bin/' in f or 'logrotate/' in f or f.rsplit('.',1)[-1] in('py','md','txt','yaml','yml','sh','service','sql','html','js','cron','timer','conf','local','rules','csv')): yield f
corpus=[]
for r in (legacy,proj):
    for f in files(r):
        try: corpus.append((f,norm((pathlib.Path(r)/f).read_text(errors='replace'))))
        except Exception: pass
if extra:
    for f in sorted(pathlib.Path(extra).glob('*.txt')): corpus.append((f.name,norm(f.read_text(errors='replace'))))
big='\n'.join(c for _,c in corpus)
n=bad=0
for p in sorted(pathlib.Path(drafts).glob('*.md')):
    for i,l in enumerate(p.read_text().split('\n'),1):
        for q in re.findall(r'"([^"]*)"',l):
            for part in re.split(r'\s*(?:\.\.\.|…)\s*',q):
                k=norm(part).strip(' .,;:')
                if len(k)<6: continue
                n+=1
                if k not in big: bad+=1; print(f'{p.name}:{i}: {part[:150]}')
print('QUOTE PARTS',n,'NOT FOUND',bad)
