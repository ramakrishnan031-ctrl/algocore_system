#!/usr/bin/env python3
"""tread.py [-H] FILE...: print the manifest's selected tests of a unit test file for reading, with their helpers and set-up code, masked
as in mread.py. Comments, blank lines and all but the first line of a docstring are left out of the print; code is complete.
-H leaves out the helpers. Nothing is imported or run."""
import ast, io, json, sys, tokenize, re, runpy
P='/home/user/a19plain/'
src=open('/home/user/a19/WIP_A19/study/tools/mread.py').read()
ns={'re':re}; exec(src[src.index('R = ['):src.index('f = sys.argv')],ns); mask=ns['mask']
M=json.load(open('/home/user/a19out/manifest_tests.json'))
args=sys.argv[1:]; nohelp='-H' in args; args=[a for a in args if a!='-H']
def comp(path):
    text=open(path,encoding='utf-8',errors='replace').read(); lines=text.split('\n')
    tree=ast.parse(text)
    doc={}
    for n in ast.walk(tree):
        if isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef,ast.Module)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant) and isinstance(n.body[0].value.value,str):
            d=n.body[0]
            for i in range(d.lineno,d.end_lineno+1): doc[i]=''
            t=[x.strip() for x in d.value.value.strip().split('\n') if x.strip()]
            if t and not isinstance(n,ast.Module): doc[d.lineno]=' '*d.col_offset+'"'+' '.join(t)[:230]+'"'
    com={}
    for tk in tokenize.generate_tokens(io.StringIO(text).readline):
        if tk.type==tokenize.COMMENT: com[tk.start[0]]=tk.start[1]
    out={}
    for i,l in enumerate(lines,1):
        if i in doc: l=doc[i]
        elif i in com: l=l[:com[i]].rstrip()
        if l.strip(): out[i]=l
    return tree,out
for f in args:
    sel=set(M[f]); tree,out=comp(P+'tests/unit/'+f)
    skip=set(); keep=set()
    for n in tree.body:
        if isinstance(n,ast.ClassDef):
            inner=[]; has=False
            for b in n.body:
                if isinstance(b,ast.FunctionDef) and b.name.startswith('test'):
                    k=f'{n.name}.{b.name}'
                    s=min([b.lineno]+[d.lineno for d in b.decorator_list])
                    if k in sel or b.name in sel: has=True; keep.update(range(s,b.end_lineno+1))
                    else: skip.update(range(s,b.end_lineno+1))
            s=min([n.lineno]+[d.lineno for d in n.decorator_list])
            istest=any(isinstance(b,ast.FunctionDef) and b.name.startswith('test') for b in n.body)
            if istest and not has: skip.update(range(s,n.end_lineno+1))
        elif isinstance(n,ast.FunctionDef) and n.name.startswith('test'):
            s=min([n.lineno]+[d.lineno for d in n.decorator_list])
            if n.name in sel: keep.update(range(s,n.end_lineno+1))
            else: skip.update(range(s,n.end_lineno+1))
        elif isinstance(n,(ast.Import,ast.ImportFrom)):
            pass
    print(f'=== {f}')
    for i,l in out.items():
        if i in skip and i not in keep: continue
        if nohelp and i not in keep: continue
        m=re.match(r' *',l).end()
        print(f"{i} {' '*(m//2)}{mask(l.strip())}")
