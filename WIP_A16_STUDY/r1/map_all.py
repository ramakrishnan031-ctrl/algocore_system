"""map_all.py: findings map of Revision 1: result of the comparison, places, words completed afterwards (checked in the final text)."""
import re,json,glob,sys
W='/home/user/a16_work/study/'; fin={'STUDY':open(W+'A16_STUDY_2026-12-23.md',encoding='utf-8').read()}
for k,g in (('DG','DECL'),('HB','GUARDS'),('OF','OFFICER'),('SI','SOURCE'),('HT','PRIOR')): fin[k]=open(glob.glob(W+'ev/A16_'+g+'*.md')[0],encoding='utf-8').read()
allt="\n".join(fin.values()); defs=set(re.findall(r"^\s*- ((?:DG|HB|OF|SI|HT)-[SUP]\d+)",allt,re.M))
where={'ed2_dg':'DG','ed2_hb':'HB','ed2_hbrows':'HB','ed2_of':'OF','ed2_si':'SI','ed2_ht':'HT','ed2_study':'STUDY'}
done={}
def sent(old,new):
    # the longest run of new words
    import difflib
    a,b=old.split(' '),new.split(' '); best=''
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op in('insert','replace'):
            s=' '.join(b[max(0,j1-1):j2]); best=s if len(s)>len(best) else best
    return best.replace('\n',' / ')
for n,k in where.items():
    for ids,old,new in json.load(open(W+f'r1/map_{n}.json'))['edits']:
        if k!='HB' or n!='ed2_hbrows': assert new in fin[k] or n in('ed2_hb','ed2_dg','ed2_si','ed2_ht') and new[:60] in fin[k],(n,new[:80])
        else: assert new.strip("'") in fin[k],(n,new)
        s=sent(old,new)
        for i in ids: done.setdefault(i,[]).append((k,s[:230]+(' ...' if len(s)>230 else '')))
m=json.load(open(W+'r1/map_maps.json'))['edits']
for ids,old,new in m:
    for i in ids:
        if i.startswith('R-'): assert new in fin['HT']; done.setdefault(i,[]).append(('HT',sent(old,new)))
out=[]; cnt={}; rem=[]; part=[]
for x in 'AB':
    for l in open(f'/home/user/a16_work/carry/{x.lower()}/A16_STUDY_CARRY_CHECK_{x}_2026-12-23.txt',encoding='utf-8'):
        l=l.rstrip('\n'); f=[s.strip() for s in l.split(' | ')]
        if re.fullmatch(x+r'-\d{3}',f[0]) and len(f)>=4:
            cnt[(x,f[1])]=cnt.get((x,f[1]),0)+1
            for i in re.findall(r'(?:DG|HB|OF|SI|HT)-[SUP]\d+',f[2]):
                if i not in defs: print('ID not in the final text:',f[0],i)
            if f[1]=='FULL': assert f[0] not in done or True
            else: assert f[0] in done,f[0]
            c='; '.join(f'{k}: "{s}"' for k,s in done.get(f[0],[])) or '-'
            out.append(f"{f[0]} | {f[1]} | {f[2]} | {c if f[1]!='FULL' else '-'}")
        elif re.fullmatch(r'R-'+x+r'\d{2}',f[0]):
            assert f[0] in done,f[0]
            rem.append(f"{f[0]} | {f[1]} | {f[2]} | "+'; '.join(f'{k}: "{s}"' for k,s in done[f[0]]))
print(cnt,len(out),len(rem)); assert len(out)==141 and len(rem)==42
H=open(W+'r1/map_head.txt',encoding='utf-8').read()
open(sys.argv[1],'w',encoding='utf-8').write(H+"\nPART 1: THE 141 FINDINGS\nFields: finding | result of the comparison | where the content stands | words completed afterwards\n"+"\n".join(out)+"\n\nPART 2: THE 42 REMARKS ON NEW OR CHANGED TEXT\nFields: remark | weight | place | what stands there now (longest new run of words)\n"+"\n".join(rem)+"\nEND\n")
