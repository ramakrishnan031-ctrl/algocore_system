# mkis.py SRCDIR OUTDIR LEGACY NEWREPO : fill in the line numbers of quoted texts. Row: IS-nnn | FILE[~hint][; FILE2[~hint]] | text ; a FILE part with explicit " L" is kept
import re,sys,glob,os
src,out,leg,new=sys.argv[1:5]
c=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'chk_is.py'),encoding='utf-8').read()
ns={}
exec('import re\n'+[l for l in c.split('\n') if l.startswith('AB=')][0]+'\n'+c[c.index('def norm'):c.index('ids=[]')],ns); AB,norm=ns['AB'],ns['norm']
cache={}
def load(f):
    if f in cache: return cache[f]
    p=os.path.join(new,f[4:]) if f.startswith('NEW:') else '/home/user/a14/audit/cm/'+f[4:]+'.txt' if f.startswith('MSG:') else os.path.join(leg,f)
    L=open(p,encoding='utf-8',errors='replace').read().split('\n'); s='';m=[]
    for i,l in enumerate(L,1):
        n=norm(l); s+=n; m+= [i]*len(n)
    cache[f]=(s,m); return cache[f]
bad=0
for f in sorted(glob.glob(src+'/f*.txt')):
    o=[]
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('#'): o.append(ln); continue
        i,fs,txt=ln.split(' | ',2); parts=[x.strip() for x in fs.split(';')]
        keep=[p for p in parts if re.search(r' (?:L\d|par\. )',p)]; au=[p for p in parts if p not in keep]
        res={p:[] for p in au}
        qs=[x for s in re.findall(r'"([^"]+)"',txt) for x in re.split(r'\s*\.\.\.\s*',s) if x.strip()]
        for q in qs:
            w=norm(q); found=False
            for p in au:
                nm,_,h=p.partition('~'); nm=nm.strip().strip('`'); s,m=load(AB.get(nm,nm)); 
                pos=[x.start() for x in re.finditer(re.escape(w),s)]
                if pos:
                    k=min(pos,key=lambda x:abs(m[x]-int(h))) if h else pos[0]
                    res[p].append((m[k],m[k+len(w)-1])); found=True; break
            if not found and not keep: print('NOT FOUND',i,'|',q[:90]); bad+=1
        seg=[]
        for p in parts:
            if p in keep: seg.append(p); continue
            nm=p.partition('~')[0].strip().strip('`'); r=sorted(set(res[p])); mg=[]
            for a,b in r:
                if mg and a<=mg[-1][1]+2: mg[-1][1]=max(mg[-1][1],b)
                else: mg.append([a,b])
            if not mg: print('NO LINES',i,nm); bad+=1; continue
            seg.append((nm if nm in AB else '`%s`'%nm)+' '+', '.join('L%d'%a if a==b else 'L%d-%d'%(a,b) for a,b in mg))
        o.append('%s | %s | %s'%(i,'; '.join(seg),txt))
    open(os.path.join(out,os.path.basename(f)),'w',encoding='utf-8').write('\n'.join(o)+'\n')
print('BAD',bad)
