p='build_rev1.py';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("from data import G,REC,Q,KD","from data import G,REC,Q,KD\nfrom recs import CG")
r("p('Prepared by: Claude. First version, for ChatGPT\\'s one review before Rama answers it (D-61, M4, clarification 4).')",
  "p(w('Prepared by: Claude (D-61, M4, clarification 4). Revision 1: ChatGPT reviewed the first version on 22-Dec-2026 (PASS, no correction) and its 14 recommendations are added in section 3, word for word. Nothing else changed.'))")
r("p('    [to be added word for word after ChatGPT\\'s review]')","p(w(CG[g][1],'    ')); p('    CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only.')")
open(p,'w',encoding='utf-8').write(s)
