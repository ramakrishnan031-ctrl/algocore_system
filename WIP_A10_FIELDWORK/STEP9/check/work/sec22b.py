import sys,re;sys.path.insert(0,'.')
from lib import lines,src,oir_entries
A=lines('AUDIT'); F=lines('AFR'); T=lines('TCR'); I=src('IS')
E=oir_entries()
def where(L,q,a=1,b=None):
    b=b or len(L); return [i+1 for i in range(a-1,b) if q in L[i]]
for cd in ('CD-5','CD-6','CD-10','CD-12','CD-13'):
    n=[i+1 for i,l in enumerate(A) if l.startswith('| '+cd+' ')]
    print(cd,n, A[n[0]-1][:700] if n else '')
    print()
q5='(a) holds; (b) holds for the residual case only'
q5b='(c) holds on the reading that the "rate limiter" of FIX-073\'s comment and of YAML L48'
q5c='includes the adapter\'s order limiter, and is not established on the reading that it means delays before `place()` (the AE check); (d) holds on the first reading'
for q in (q5,q5b,q5c): print(where(A,q))
print('IC-011', 'ISSUE (latent) proposed' in I)
for k,f in [('A10-01','Resolution'),('A10-01','Next action'),('A10-02','Resolution')]:
    print(k,f,E[k][f][0])
print('ans1', 'OPEN. Do not choose Reading 1 or Reading 2 and do not give a KNOWN DEFECT on the basis of this unanswered question.' in ' '.join(t for _,t in E['A10-01'].values()))
print('na1', 'The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10).' in E['A10-01']['Next action'][1])
for k in ('A10-01','A10-02'):
    print(k,'res(1)', "the finding's result, classification, severity words and latent labels as in the AUDIT" in E[k]['Resolution'][1])
for k in ('A10-04','A10-07'):
    print(k, [f for f,(n,t) in E[k].items() if 'its question and source wording unchanged' in t])
for q in ["unclassified and not counted on A10's side","surfaced at step 8 for Rama's awareness, not as a new history question and not re-asking A09-07","carried into the A10 RECONCILED TOPIC RECORD","This is a deviation from D-48's sequence, not compliance with it."]:
    print(where(A,q),q[:60])
print(where(A,'AL-M02'))
for q in ['batch 8 recorded, the last; the RECONCILED TOPIC RECORD (steps 9 and 10) follows',"The AUDIT's questions are raised with Rama in the issue discussion (step 8).","none of its questions has been raised with Rama","Not started (step 10).","A10-01 to A10-41 (Open Issues Register; batches 1 to 8)","None yet."]:
    print('TCR',where(T,q,179,197),q[:60])
for q in ['not approved by Rama','45, proposed']:
    print('AFR',where(F,q,1767,1900)); 
O=lines('OIR'); print('OIR not approved', where(O,'not approved by Rama',5907,5912))
print(F[1768][:600]); print(F[1770][:300]); print(O[5908][:600])
