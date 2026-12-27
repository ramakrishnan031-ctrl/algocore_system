"""chk.py FROM TO: for the TF rows FROM..TO prints the remark and the cited tests (masked, short), for the line-by-line check"""
import re,ast,sys,subprocess
sys.path.insert(0,'tools')
seen=set()
for l in open('out/tf_table.md'):
    m=re.match(r'\| TF-(\d+) \| (A\d\d \S+) \| (.*) \| (\w[^|]*) \| (\w) \| (.*?) \| (.*) \|$',l)
    if not m or not int(sys.argv[1])<=int(m[1])<=int(sys.argv[2]): continue
    print('\n#### TF-%s %s [%s] %s\n  >> %s'%(m[1],m[2],m[5],m[6],m[7]))
    for f,rest in re.findall(r'(test_\w+\.py):([^;]*)',m[6]):
        p='tests/unit/'+f; src=open('/home/user/a19plain/'+p).read(); L=src.split('\n'); T=ast.parse(src)
        F=[n for n in ast.walk(T) if isinstance(n,ast.FunctionDef)]
        for x in re.findall(r'\d+',rest)[:4]:
            x=int(x); c=[n for n in F if min([n.lineno]+[d.lineno for d in n.decorator_list])<=x<=n.end_lineno]
            if not c: print('   --',f,x,'(no function):',L[x-1][:110]); continue
            n=min(c,key=lambda n:n.end_lineno-n.lineno)
            if (f,n.lineno) in seen: print('   -- seen',f,n.name); continue
            seen.add((f,n.lineno))
            o=subprocess.run([sys.executable,'-I','-B','/home/user/a19/WIP_A19/study/tools/mread.py',p,str(n.lineno),str(n.end_lineno)],cwd='/home/user/a19plain',capture_output=True,text=True).stdout.split('\n')
            doc=ast.get_docstring(n,clean=False); a=n.body[0].end_lineno if doc is not None else n.lineno
            print('   --',f,n.name,n.lineno,'| doc:',(doc or '')[:150].replace('\n',' '))
            k=0
            for y in o:
                g=re.match(r' *(\d+)  (.*)',y)
                if not g or not g[2].strip() or int(g[1])<=a or re.match(r'\s*(#|print|store\.close|from |import )',g[2]): continue
                k+=1
                if k>int(sys.argv[3]) and 'assert' not in g[2]: continue
                print('     ',g[1],re.sub(r'  +',' ',g[2])[:112])
