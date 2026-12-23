import json,hashlib,textwrap,re
P='/home/user/a17/pkg/package/'; R='/home/user/a17/'
F1,F2,F3=json.load(open(R+'pkg/map.json'))
t="""TRADING_SYSTEM-v2_redesign (algocore_system)
A17 STUDY: MAP OF ALL FINDINGS OF THE HELPERS AND WHAT BECAME OF THEM
Date of work (IST): 24-Dec-2026. From: Claude. For: ChatGPT. Working material; it does not go to main (D-17).
Made by a script from the helpers' own files; the full text of every finding stands in the three joined reports (files 10 to 12 of the package).

Reading it. Part 1: the 211 findings on the first version. "FULL", "PART", "MISSING" is the helper's verdict in round 2 on the corrected text;
"open points" are the numbers of the round 2 points that belong to the finding ("-": none; a few numbers are named with a FULL finding because
the same helper added a further point there). Part 2: the 127 points of round 2, with the helper's verdict in round 3. Part 3: the 11
remarks of round 3, with the verdict in round 4, and the one remark of round 4. No finding was rejected.
Files: UL units, HD hooks, SG security, DK dependencies, FI inventory, PI handoffs, ST or STUDY the main file.

PART 1. ROUND 1 (211): ID | level | place | round 2 | open points
"""
t+='\n'.join(' | '.join(f) for f in F1)
t+='\n\nPART 2. ROUND 2 (127): ID | level | place | carried in round 3\n'+'\n'.join(' | '.join(f) for f in F2)
t+='\n\nPART 3. ROUNDS 3 AND 4: ID | level | place | carried in round 4\n'+'\n'.join(' | '.join(f[:3]+['YES']) for f in F3)
t+='\nR4-C01 | MINOR | STUDY 1.5 | taken over in the exact words of the helper, who had read them against the sources and needed no further reading\n\nEND\n'
t=re.sub(r'\n\n(PART 3)',r'\n\n\1',t)
open(P+'A17_STUDY_FINDINGS_MAP_2026-12-24.txt','w',encoding='utf-8').write(t)
for x in 'abc':
    X=x.upper(); o=f"A17 STUDY: REPORTS OF HELPER {X}, ROUNDS 1 TO 4, JOINED\nWorking material for ChatGPT's review; it does not go to main (D-17). Each part is the file on branch wip/a17-study-check-{x}, unchanged.\n"
    for n,f in enumerate([f'check/{x}/A17_STUDY_CHECK_FINDINGS_{X}_2026-12-23.txt',f'check2/{x}/A17_STUDY_CHECK_ROUND_2_{X}_2026-12-24.txt',f'check3/{x}/A17_STUDY_CHECK_ROUND_3_{X}_2026-12-24.txt',f'check4/{x}/A17_STUDY_CHECK_ROUND_4_{X}_2026-12-24.txt'],1):
        b=open(R+f,encoding='utf-8').read(); o+=f"\n{'='*30} ROUND {n}: {f.split('/')[-1]} (SHA-256 {hashlib.sha256(b.encode()).hexdigest()}) {'='*30}\n\n"+b.rstrip()+'\n'
    open(P+f'A17_STUDY_CHECK_REPORT_HELPER_{X}_2026-12-24.txt','w',encoding='utf-8').write(o)
