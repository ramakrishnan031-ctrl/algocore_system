# doccom.py FILE... : docstrings and comments with line numbers (read as text; nothing is imported)
import sys,ast,tokenize,io
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read(); L=t.split('\n'); keep=set()
    for n in ast.walk(ast.parse(t)):
        if isinstance(n,(ast.Module,ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant) and isinstance(n.body[0].value.value,str):
            b=n.body[0]; keep|=set(range(b.lineno,b.end_lineno+1))
            if not isinstance(n,ast.Module): keep.add(n.lineno)
    for k in tokenize.generate_tokens(io.StringIO(t).readline):
        if k.type==tokenize.COMMENT: keep.add(k.start[0])
    print('=====',f,len(L))
    for i in sorted(keep): print(i,L[i-1])
