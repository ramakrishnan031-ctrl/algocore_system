"""setcheck.py ANSWER_FILE CHANGES_OUT : puts section 15.1 (tpl/check_none.txt) with the time of Rama's answer and the counts of mk_changes.py into
tpl/values.txt. Only for OPTION=none."""
import re,sys
W='/home/user/a20/audit/au/tpl/'
A=dict(l.strip().split("=",1) for l in open(sys.argv[1],encoding="utf-8") if "=" in l); o=open(sys.argv[2],encoding="utf-8").read()
assert A["OPTION"]=="none" and re.fullmatch("[0-9]{2}:[0-9]{2}",A["TIME"])
g=lambda p: re.search(p,o,re.M).group(1)
assert re.search(r"^RESULTS CHANGED \[\]$",o,re.M) and re.search(r"^NEW \[\] GONE \[\]$",o,re.M) and re.search(r"^RECORDS 62 62 62 62$",o,re.M)
t=open(W+'check_none.txt',encoding='utf-8').read().rstrip('\n')
for k,x in (("TIME",A["TIME"]),("S2",g(r"^SECOND READING (\d+) ")),("S3",g(r"^THIRD READING (\d+) ")),("S4",g(r"^FOURTH READING (\d+) ")),("ANY",g(r"^ANY (\d+)$"))): assert t.count("{{"+k+"}}")==1; t=t.replace("{{"+k+"}}",x)
assert "{{" not in t and "\\n" not in t
v=open(W+'values.txt',encoding='utf-8').read().split('\n'); n=[i for i,l in enumerate(v) if l.startswith('CHECK=')]; assert len(n)==1
v[n[0]]='CHECK='+t.replace('\n','\\n'); open(W+'values.txt','w',encoding='utf-8').write('\n'.join(v)); print('CHECK set',len(t))
