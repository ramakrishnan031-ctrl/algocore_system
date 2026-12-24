import re,sys
class F:
    def __init__(s,p): s.p=p; s.t=open(p,encoding='utf-8').read(); s.n=0
    def sub(s,old,new):
        c=s.t.count(old)
        if c!=1: raise SystemExit(f"{s.p}: {c} hits for: {old[:110]!r}")
        s.t=s.t.replace(old,new); s.n+=1
    def st(s,i,new):
        """replace the whole one-line statement '- ID ...'"""
        m=re.findall(rf"^- {re.escape(i)}(?=[ :]).*$",s.t,re.M)
        if len(m)!=1: raise SystemExit(f"{s.p}: {len(m)} statements {i}")
        assert new.startswith(i), new[:40]
        s.t=s.t.replace(m[0],"- "+new); s.n+=1
    def add(s,i,extra):
        """append a text to the statement"""
        m=re.findall(rf"^- {re.escape(i)}(?=[ :]).*$",s.t,re.M)
        if len(m)!=1: raise SystemExit(f"{s.p}: {len(m)} statements {i}")
        s.t=s.t.replace(m[0],m[0]+" "+extra); s.n+=1
    def after(s,i,new):
        m=re.findall(rf"^- {re.escape(i)}(?=[ :]).*$",s.t,re.M)
        if len(m)!=1: raise SystemExit(f"{s.p}: {len(m)} statements {i}")
        s.t=s.t.replace(m[0],m[0]+"\n- "+new); s.n+=1
    def save(s): open(s.p,'w',encoding='utf-8').write(s.t); print(s.p.split('/')[-1],s.n,"edits")
ST='../'+'root'+'/A17_STUDY_2026-12-23.md'
