"""setcheck.py ANSWER_FILE : puts section 15.1 (tpl/check_none.txt) with the time of Rama's answer into tpl/values.txt. Only for OPTION=none."""
import sys
W='/home/user/a20/audit/au/tpl/'
A=dict(l.strip().split("=",1) for l in open(sys.argv[1],encoding="utf-8") if "=" in l)
assert A["OPTION"]=="none" and len(A["TIME"])==5
t=open(W+'check_none.txt',encoding='utf-8').read().rstrip('\n').replace("{{TIME}}",A["TIME"]); assert "{{" not in t and "\\n" not in t
v=open(W+'values.txt',encoding='utf-8').read().split('\n'); n=[i for i,l in enumerate(v) if l.startswith('CHECK=')]; assert len(n)==1
v[n[0]]='CHECK='+t.replace('\n','\\n'); open(W+'values.txt','w',encoding='utf-8').write('\n'.join(v)); print('CHECK set',len(t))
