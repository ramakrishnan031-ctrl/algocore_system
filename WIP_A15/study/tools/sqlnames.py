#!/usr/bin/env python3
"""Text-only check of column names in SQL texts of A15 programs against the CREATE TABLE texts of the snapshot.
Nothing legacy is run or loaded: the .sql files and the .py files are read as text (Python files with ast only), and names are compared.
Usage: python3 -I sqlnames.py <relpath-or-dir> [...]
Prints: file | line | table set | names not found in any table of the query."""
import ast,re,sys,os,glob
B='/home/user/a15/plain/'
KW=set('''select from where and or not in is null like glob between exists case when then else end as on join left right inner outer cross natural
group by order having limit offset distinct all union except intersect asc desc collate nocase with recursive over partition rows range preceding
following current row unbounded filter cast text integer real numeric blob true false values insert into update set delete replace using escape
if table create index primary key unique default check references foreign indexed nulls first last materialized window'''.split())
def split_tables(txt):
    out={}
    for m in re.finditer(r'CREATE\s+(?:TEMP\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?["\']?([A-Za-z_][A-Za-z0-9_]*)["\']?\s*\(',txt,re.I):
        i=j=m.end(); d=1
        while j<len(txt) and d:
            if txt.startswith('--',j):
                k=txt.find('\n',j); j=len(txt) if k<0 else k; continue
            c=txt[j]
            if c=="'":
                k=txt.find("'",j+1); j=j if k<0 else k
            elif c=='(': d+=1
            elif c==')': d-=1
            j+=1
        body=re.sub(r'--[^\n]*','',txt[i:j-1]); parts=[];d=0;cur=''
        for c in body:
            if c=='(':d+=1
            if c==')':d-=1
            if c==',' and d==0: parts.append(cur);cur=''
            else: cur+=c
        parts.append(cur); cols=set()
        for p in parts:
            w=p.strip().split()
            if not w: continue
            n=w[0].strip('"`[]')
            if n.upper() in('PRIMARY','UNIQUE','FOREIGN','CHECK','CONSTRAINT'): continue
            cols.add(n.lower())
        out.setdefault(m.group(1).lower(),set()).update(cols)
    return out
REAL={}
for f in('core/schema.sql','core/analytics_schema.sql'):
    for t,c in split_tables(open(B+f,encoding='utf-8').read()).items(): REAL.setdefault(t,set()).update(c)
for f in('core/schema.sql','core/analytics_schema.sql'):
    for m in re.finditer(r'CREATE\s+VIEW\s+(?:IF\s+NOT\s+EXISTS\s+)?([A-Za-z_][A-Za-z0-9_]*)',open(B+f,encoding='utf-8').read(),re.I): REAL.setdefault(m.group(1).lower(),{'*'})
def fold(n):
    if isinstance(n,ast.Constant) and isinstance(n.value,str): return n.value
    if isinstance(n,ast.JoinedStr):
        return ''.join(v.value if isinstance(v,ast.Constant) else ' ? ' for v in n.values)
    if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Add):
        a,b=fold(n.left),fold(n.right)
        if a is None and b is None: return None
        return (a if a is not None else ' ? ')+(b if b is not None else ' ? ')
    if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Mod):
        a=fold(n.left)
        return None if a is None else re.sub(r'%[sd]',' ? ',a)
    if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='format':
        a=fold(n.func.value)
        return None if a is None else re.sub(r'\{[^}]*\}',' ? ',a)
    return None
def check(sql):
    s=re.sub(r"'(?:[^']|'')*'"," '' ",re.sub(r'--[^\n]*','',sql))
    s=re.sub(r'/\*.*?\*/',' ',s,flags=re.S)
    tabs={}; unk=set()
    ctes=set(x.lower() for x in re.findall(r'(?:\bWITH\s+(?:RECURSIVE\s+)?|,\s*)([A-Za-z_]\w*)\s*(?:\([^)]*\))?\s+AS\s*\(',s,re.I))
    for m in re.finditer(r'\b(?:FROM|JOIN|INTO|UPDATE)\s+(?:[A-Za-z_]\w*\.)?([A-Za-z_]\w*)(?:\s+(?:AS\s+)?([A-Za-z_]\w*))?',s,re.I):
        t=m.group(1).lower(); a=(m.group(2) or '').lower()
        if t in KW: continue
        if t in ctes: tabs[t]=None; 
        elif t in REAL: tabs[t]=t
        else: unk.add(t); tabs[t]=None
        if a and a not in KW: tabs[a]=t if t in REAL and t not in ctes else None
    names=set(x.lower() for x in re.findall(r'\bAS\s+([A-Za-z_]\w*)',s,re.I))
    bad=[]
    open_=any(v is None for v in tabs.values()) or bool(re.search(r'\(\s*SELECT\b',s,re.I) and re.search(r'\)\s*(?:AS\s+)?[A-Za-z_]\w*\s*(?:WHERE|ON|GROUP|ORDER|LIMIT|$)',s,re.I))
    allc=set().union(*[REAL[v] for v in tabs.values() if v]) if tabs else set()
    toks=list(re.finditer(r'(?:([A-Za-z_]\w*)\.)?([A-Za-z_]\w*)(\s*\()?',s))
    for m in toks:
        q,n,f=(m.group(1) or '').lower(),m.group(2).lower(),m.group(3)
        if f and n not in tabs: continue
        if n in KW or n in tabs or n in names or n in ctes or n in('rowid','sqlite_master','excluded'): continue
        if s[m.start()-1:m.start()] in(':','@'): continue
        if q:
            if q in tabs and tabs[q]:
                if n not in REAL[tabs[q]] and '*' not in REAL[tabs[q]]: bad.append(q+'.'+n)
            continue
        if not open_ and '*' not in allc and n not in allc: bad.append(n)
    return sorted(set(t for t in tabs if tabs[t]==t)),sorted(unk),sorted(set(bad))
def run(rel):
    p=B+rel; src=open(p,encoding='utf-8').read()
    if rel.endswith('.sql'): return 0,0
    tree=ast.parse(src); seen=set(); n=b=0
    for nd in ast.walk(tree):
        if id(nd) in seen: continue
        s=fold(nd) if isinstance(nd,(ast.Constant,ast.JoinedStr,ast.BinOp,ast.Call)) else None
        if s is None: continue
        for c in ast.walk(nd): seen.add(id(c))
        if not re.match(r'^\s*(SELECT|WITH|INSERT|UPDATE|DELETE|REPLACE)\b',s,re.I) or not re.search(r'\b(FROM|INTO|UPDATE)\b',s,re.I): continue
        n+=1; t,u,x=check(s)
        if u or x: b+=1; print(f'{rel}|{nd.lineno}|tables {",".join(t) or "-"}|unknown tables {",".join(u) or "-"}|names not found {",".join(x) or "-"}')
    return n,b
if __name__=='__main__':
    N=BB=0; fs=[]
    for a in sys.argv[1:]:
        fs+= [os.path.relpath(f,B) for f in sorted(glob.glob(B+a+'/**/*.py',recursive=True))] if os.path.isdir(B+a) else [a]
    for f in fs:
        n,b=run(f); N+=n; BB+=b
    print('files',len(fs),'SQL texts',N,'with a name to look at',BB)
