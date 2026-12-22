"""is_edit.py ROWSDIR EDITFILE : '~ IS-nnn | src | subj' replaces a row; '+ fN IS-nnn | src | subj' adds at the end of file fN."""
import sys,re
d=sys.argv[1]; n=0
for l in open(sys.argv[2],encoding='utf8'):
    l=l.rstrip('\n')
    if not l or l.startswith('//'): continue
    if l[0]=='~':
        r=l[2:]; i=r.split(' | ')[0]; done=0
        for k in range(1,11):
            f='%s/f%d.txt'%(d,k); t=open(f,encoding='utf8').read()
            m=re.search('^'+i+r' \| .*$',t,re.M)
            if m: open(f,'w',encoding='utf8').write(t[:m.start()]+r+t[m.end():]); done+=1
        assert done==1,(i,done)
    elif l[0]=='+':
        f,r=l[2:].split(' ',1); p='%s/%s.txt'%(d,f); t=open(p,encoding='utf8').read()
        i=r.split(' | ')[0]; assert i+' |' not in t,i
        open(p,'w',encoding='utf8').write(t.rstrip('\n')+'\n'+r+'\n')
    else: raise SystemExit('BAD '+l[:60])
    n+=1
print('is edits',n)
