#!/usr/bin/env python3
"""tread2.py [-H] FILE...: compact form of tread.py. One line for each statement with its first line number (statements re-written on one
line by ast.unparse); left out: comments, docstrings after ~170 characters, print calls, messages of assert statements, the hand-run list
at the end of a file, column lists of long INSERT texts. Tests of the file outside the manifest are not shown. Nothing is imported or run."""
import ast, json, re, sys
P='/home/user/a19plain/'
src=open('/home/user/a19/WIP_A19/study/tools/mread.py').read()
ns={'re':re}; exec(src[src.index('R = ['):src.index('f = sys.argv')],ns); mask=ns['mask']
M=json.load(open('/home/user/a19out/manifest_tests.json'))
args=sys.argv[1:]; nohelp='-H' in args; args=[a for a in args if a!='-H']
C=(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.If,ast.For,ast.While,ast.With,ast.Try)
def one(n):
    if isinstance(n,ast.Assert): n=ast.Assert(test=n.test,msg=None)
    s=ast.unparse(n).replace('\\n',' '); s=re.sub(r'\s+',' ',s)
    s=re.sub(r'(INSERT (?:OR \w+ )?INTO \w+) ?\([^)]{60,}\)',r'\1 (..)',s)
    return s[:900]
def em(n,ind,s): print(f"{n} {' '*ind}{mask(s)}")
def isdoc(b): return isinstance(b,ast.Expr) and isinstance(b.value,ast.Constant) and isinstance(b.value.value,str)
def walk(body,ind):
    for b in body:
        if isdoc(b): em(b.lineno,ind,'"'+re.sub(r'\s+',' ',b.value.value.strip())[:170]+'"'); continue
        if isinstance(b,ast.Expr) and isinstance(b.value,ast.Call) and getattr(b.value.func,'id','')=='print': continue
        if not isinstance(b,C): em(b.lineno,ind,one(b)); continue
        if isinstance(b,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
            for d in b.decorator_list: em(d.lineno,ind,'@'+one(d))
            if isinstance(b,ast.ClassDef): h='class '+b.name+('('+','.join(ast.unparse(x) for x in b.bases)+')' if b.bases else '')
            else: h='def '+b.name+'('+re.sub(r': [\w\[\], .|]+?(?=,|$|=| =)','',ast.unparse(b.args))+')'
            em(b.lineno,ind,h+':'); walk(b.body,ind+1); continue
        if isinstance(b,ast.If): h='if '+ast.unparse(b.test)
        elif isinstance(b,ast.While): h='while '+ast.unparse(b.test)
        elif isinstance(b,ast.For): h=f'for {ast.unparse(b.target)} in {ast.unparse(b.iter)}'
        elif isinstance(b,ast.With): h='with '+', '.join(ast.unparse(i) for i in b.items)
        else: h='try'
        em(b.lineno,ind,re.sub(r'\s+',' ',h)+':'); walk(b.body,ind+1)
        for x in getattr(b,'handlers',[]): em(x.lineno,ind,'except '+(ast.unparse(x.type) if x.type else '')+(' as '+x.name if x.name else '')+':'); walk(x.body,ind+1)
        if getattr(b,'orelse',[]): em(b.orelse[0].lineno,ind,'else:'); walk(b.orelse,ind+1)
        if getattr(b,'finalbody',[]): em(b.finalbody[0].lineno,ind,'finally:'); walk(b.finalbody,ind+1)
for f in args:
    sel=set(M[f]); tree=ast.parse(open(P+'tests/unit/'+f,encoding='utf-8',errors='replace').read())
    out=[]
    for n in tree.body:
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
            t=n.name.startswith('test')
            if (t and n.name not in sel) or n.name=='run_all_tests' or (nohelp and not t): continue
        elif isinstance(n,ast.ClassDef):
            ts=[b for b in n.body if isinstance(b,(ast.FunctionDef,ast.AsyncFunctionDef)) and b.name.startswith('test')]
            if ts:
                n.body=[b for b in n.body if b not in ts or f'{n.name}.{b.name}' in sel or b.name in sel]
                if not any(b in ts for b in n.body): continue
            elif nohelp: continue
        elif isinstance(n,ast.If) and '__main__' in ast.unparse(n.test): continue
        elif nohelp: continue
        out.append(n)
    print('=== '+f); walk(out,0)
