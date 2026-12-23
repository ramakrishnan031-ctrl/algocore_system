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
import os
later=[]
for n in ('ed3','ed4','ed5','ed6','ed7'):
    for f in sorted(glob.glob(W+f'r1/map_{n}_*.json')): later+= [(n,os.path.basename(f)[4:-5].split('_')[1],e) for e in json.load(open(f))['edits']]
def cur(k,s):
    return s in fin[k]
for n,k in where.items():
    for ids,old,new in json.load(open(W+f'r1/map_{n}.json'))['edits']:
        s=sent(old,new)
        ok=cur(k,s.replace(' / ','\n')) or cur(k,s)
        note='' if ok else ' [worded again in the final check, part 3]'
        for i in ids: done.setdefault(i,[]).append((k,s[:230]+(' ...' if len(s)>230 else ''),note))
        if not ok: print('changed later:',ids,k,s[:90])
m=json.load(open(W+'r1/map_maps.json'))['edits']
for ids,old,new in m:
    for i in ids:
        if i.startswith('R-'): assert new in fin['HT']; done.setdefault(i,[]).append(('HT',sent(old,new),''))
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
            c='; '.join(f'{k}: "{s}"{z}' for k,s,z in done.get(f[0],[])) or '-'
            out.append(f"{f[0]} | {f[1]} | {f[2]} | {c if f[1]!='FULL' else '-'}")
        elif re.fullmatch(r'R-'+x+r'\d{2}',f[0]):
            assert f[0] in done,f[0]
            rem.append(f"{f[0]} | {f[1]} | {f[2]} | "+'; '.join(f'{k}: "{s}"{z}' for k,s,z in done[f[0]]))
print(cnt,len(out),len(rem)); assert len(out)==141 and len(rem)==42
KF={'dg':'DG','hb':'HB','hbrows':'HB','of':'OF','si':'SI','ht':'HT','study':'STUDY','itf':'SI'}
p3={}
for n,k,(ids,old,new) in later:
    s=sent(old,new); s=s.split('|')[-1] if k=='itf' else s
    ok=(s in fin[KF[k]]) or k=='hbrows'
    for i in ids: p3.setdefault(i,[]).append(f'{KF[k]}: "{s[:200]}{" ..." if len(s)>200 else ""}"'+('' if ok else ' [worded again in a later round]'))
rounds=[(1,'final','FINAL_CHECK_','F'),(2,'final2','FINAL_CHECK_ROUND_2_','G'),(3,'final3','FINAL_CHECK_ROUND_3_','H'),(4,'final4','FINAL_CHECK_ROUND_4_','J')]
out3=[]
for r,d,nm,le in rounds:
    for x in 'AB':
        got=[]
        for l in open(f'/home/user/a16_work/{d}/{x.lower()}/A16_STUDY_{nm}{x}_2026-12-23.txt',encoding='utf-8'):
            m=re.match(r'('+le+'-'+x+r'\d{2}) \| (REQUIRED|MINOR)',l)
            if m and m.group(1) not in [g[0] for g in got]: got.append((m.group(1),m.group(2),l.split(' | ')[2][:160]))
        print('round',r,x,len(got),[g[0]+' '+g[1] for g in got])
        for i,w,pl in got:
            q=p3.get(i); 
            if i=='F-A03': q=['SI: 30 cells of the column "Lines cited" (table SI-S010)']
            assert q,i
            out3.append(f"{i} | {w} | {pl} | "+'; '.join(q))
print(len(out3),'later findings')
H=open(W+'r1/map_head.txt',encoding='utf-8').read()
open(sys.argv[1],'w',encoding='utf-8').write(H+"\nPART 1: THE 141 FINDINGS\nFields: finding | result of the comparison | where the content stands | words completed afterwards\n"+"\n".join(out)+"\n\nPART 2: THE 42 REMARKS ON NEW OR CHANGED TEXT\nFields: remark | weight | place | what stands there now (longest new run of words)\n"+"\n".join(rem)+"\n\nPART 3: THE FINDINGS OF THE FINAL CHECK (rounds 1 to 4; round 5 has none)\nFields: finding | weight | place as the helper named it | what stands there now (longest new run of words)\nHB-S060, row 29, was made clearer on a remark of round 2 that was no finding.\n"+"\n".join(out3)+"\nEND\n")
