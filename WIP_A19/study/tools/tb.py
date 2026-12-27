"""tb.py FILE LINE...: prints the test function that holds each line, masked by the study's reader, without docstrings' blank lines"""
import ast,sys,subprocess
f=sys.argv[1]; src=open('/home/user/a19plain/'+f).read(); t=ast.parse(src)
F=[n for n in ast.walk(t) if isinstance(n,(ast.FunctionDef,))]
for L in map(int,sys.argv[2:]):
    c=[n for n in F if n.lineno<=L<=n.end_lineno]
    if not c: print('NONE',L); continue
    n=min(c,key=lambda n:n.end_lineno-n.lineno); e=min(n.end_lineno,n.lineno+44)
    print('==',f.split('/')[-1],n.name)
    o=subprocess.run([sys.executable,'-I','-B','/home/user/a19/WIP_A19/study/tools/mread.py',f,str(n.lineno),str(e)],cwd='/home/user/a19plain',capture_output=True,text=True).stdout
    print('\n'.join(x[:128] for x in o.split('\n') if len(x)>6))
