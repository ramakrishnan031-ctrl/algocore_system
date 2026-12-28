import sys
class F:
    def __init__(s,p): s.p=p; s.t=open(p,encoding='utf-8').read(); s.n=0
    def r(s,old,new,cnt=1):
        c=s.t.count(old)
        if c!=cnt: print('!! count',c,'for',old[:90]); sys.exit(1)
        s.t=s.t.replace(old,new); s.n+=1
    def save(s): open(s.p,'w',encoding='utf-8').write(s.t); print(s.p,s.n,'edits')
