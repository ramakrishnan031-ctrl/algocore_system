p='request.txt';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("committed in b5fb9a17. Nothing has been asked","committed in b5fb9a17 (your PUSH VERIFIED of 22-Dec-2026). Nothing has been asked")
r("4. FILES (SHA-256)\n@SHA@\n","4. FILES (SHA-256)\n@SHA@\nThe third file is the AUDIT exactly as committed in b5fb9a17, for your check of the lines.\n")
open(p,'w',encoding='utf-8').write(s)
p='pack.sh';s=open(p,encoding='utf-8').read()
r("SHA=$(cd pkg; sha256sum $S $T)","AU=A12_AUDIT_2026-12-21.md; git -C /home/user/algocore_system show \"b5fb9a17:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/$AU\" > pkg/$AU; SHA=$(cd pkg; sha256sum $S $T $AU)")
open(p,'w',encoding='utf-8').write(s)
