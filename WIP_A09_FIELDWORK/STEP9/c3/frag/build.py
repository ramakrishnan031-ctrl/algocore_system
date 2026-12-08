import json,os,sys,re
S='/home/claude/a09_fieldwork/STEP9/c3/frag/'
OUT='/home/claude/a09_fieldwork/STEP9/c3/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md'
secmap={'PD':'4.1','PS':'4.2','RE':'4.3','FL':'4.4','LR':'4.5','GA':'4.6','XC':'4.7 to 4.10'}
def tableA():
    r=json.load(open(S+'appA.json'))
    out=['| Entry | Owning part (AUDIT section) | Records that take it | Disposition words in its cell |','|---|---|---|---|']
    for iid,part,sec,recs,kw in r:
        out.append(f'| {iid} | {part} ({sec}) | {recs} | {kw} |')
    return '\n'.join(out)
gen={'<!-- APPENDIX_A_TABLE -->':tableA}
for name in ['gen_tables.py']:
    if os.path.exists(S+name):
        ns={}; exec(open(S+name).read(),ns); gen.update(ns['GEN'])
frags=sorted(f for f in os.listdir(S) if re.match(r'f\d\d_.*\.md$',f))
txt=''.join(open(S+f,encoding='utf-8').read() for f in frags)
for k,fn in gen.items():
    if k in txt: txt=txt.replace(k,fn())
assert '<!--' not in txt, 'placeholder left'
open(OUT,'w',encoding='utf-8').write(txt)
print('fragments',frags,'lines',txt.count('\n'))
