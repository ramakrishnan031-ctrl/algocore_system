import re,sys,difflib
from recs import CG; from data import G
n=lambda x:' '.join(x.split())
new=open(sys.argv[1],encoding='utf-8').read(); old=open('pkg/A12_COMBINED_ISSUE_SHEET_FOR_RAMA_2026-12-22.txt',encoding='utf-8').read(); raw=n(open('chatgpt_review.txt',encoding='utf-8').read())
assert list(CG)==[g[0] for g in G]
ok=0
for g in G:
    blk=new[new.index(f'\n{g[0]} - '):]; blk=blk[:blk.index("\n  Covers: ")]
    x=blk[blk.index("ChatGPT's recommendation (for the new system only)\n")+len("ChatGPT's recommendation (for the new system only)\n"):blk.index("  Rama's treatment for")]
    body,lab=x.rsplit('    CARRIED FORWARD',1); ok+= n(body)==n(CG[g[0]][1]) and n(body) in raw and n('CARRIED FORWARD'+lab)=='CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.'
print('V1 blocks equal to ChatGPT text, under their own group, with label:',ok,'of 14')
back=new
for g in G:
    i=back.index(f'\n{g[0]} - '); a=back.index("ChatGPT's recommendation (for the new system only)\n",i)+len("ChatGPT's recommendation (for the new system only)\n"); b=back.index("  Rama's treatment for",a); back=back[:a]+"    [to be added word for word after ChatGPT's review]\n"+back[b:]
d=[l for l in difflib.unified_diff(old.splitlines(),back.splitlines(),lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---')]
print('V2 lines that differ from the reviewed sheet apart from the 14 blocks:'); print('\n'.join('   '+l for l in d))
print('V3 blank treatment fields:',len(re.findall(r"Rama's treatment for TG\d+ \(T1 / T2 / T3\): ______ ",new)),'| max line',max(map(len,new.split('\n'))))
