"""cite.py: for every file:line cited in the F lines print the named test function (from the inventory) that holds the line, or the text of the line."""
import re,json,glob
inv={r['path'].split('/')[-1]:r for r in json.load(open('/home/user/a19out/inventory.json'))}
bad=0
for p in sorted(glob.glob('notes/N4_area*')):
    for l in open(p):
        if not l.startswith('F|'): continue
        _,f,v,t,why=l.rstrip().split('|',4); cur=None; o=[]
        for tok in re.finditer(r'(test_\w+\.py)|(?<![\w.])(\d{2,4})(?:-(\d+))?',t):
            if tok.group(1): cur=tok.group(1); continue
            if not cur: continue
            a=int(tok.group(2)); r=inv[cur]
            hit=[x for x in r['tests'] if x['line']<=a<=x['end']]
            src=open('/home/user/a19plain/'+r['path']).read().split('\n')
            if a>len(src): bad+=1; o.append('BAD %s %d'%(cur,a)); continue
            o.append('%d%s:%s'%(a,'='if hit and hit[0]['line']==a else '~',hit[0]['name'].split('.')[-1][5:60] if hit else '«'+src[a-1].strip()[:50]+'»'))
        print(f,v,'; '.join(o))
print('BAD',bad)
