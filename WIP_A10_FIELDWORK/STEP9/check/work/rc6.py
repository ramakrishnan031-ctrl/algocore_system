# Checker's independent re-check of step-9 C6: register changes between 62d3e5e (A09 closed) and 0899107.
import sys,re,difflib,collections;sys.path.insert(0,'.')
import lib
for k in ('AFR','OIR','DR','TCR'):
    old=lib.lines(k,'62d3e5e'); new=lib.lines(k)
    sm=difflib.SequenceMatcher(a=old,b=new,autojunk=False)
    ops=[(t,i1+1,i2,j1+1,j2) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal']
    print(k, 'old',len(old),'new',len(new), ops)
    for t,i1,i2,j1,j2 in ops:
        if t=='replace':
            for a,b in zip(old[i1-1:i2],new[j1-1:j2]):
                print('   prefix' if b.startswith(a) else '   CHANGED', repr(a[:100]), '->', repr(b[:100]) if not b.startswith(a) else '')
    vers=re.findall(r'(\d+)(?:st|nd|rd|th) version', new[4]); 
    print('   max version mentioned', max(map(int,vers)) if vers else None)
