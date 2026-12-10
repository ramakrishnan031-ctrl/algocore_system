# Checker's re-check of D2 and R5.
import sys,re;sys.path.insert(0,'.')
import lib
F=lib.lines('AFR'); O=lib.lines('OIR'); T=lib.lines('TCR')
afr='\n'.join(F[1766:1900]); oir='\n'.join(O[5906:6571]); tcr='\n'.join(T[178:197])
for t in ['AL-M02','AL-12','P-07','P-17','RE-11','RE-28','A09-07','PENDING_FILL']:
    print(t, 'AFR',len(re.findall(r'(?<![\w-])'+re.escape(t)+r'\b',afr)),'OIR',len(re.findall(r'(?<![\w-])'+re.escape(t)+r'\b',oir)),'TCR',len(re.findall(r'(?<![\w-])'+re.escape(t)+r'\b',tcr)))
p=tcr.find('AL-M02'); print('TCR ctx', tcr[max(0,p-120):p+120])
for t in ['STUDY revision','later STUDY','section 13','STUDY correction']:
    print('R5',t,'AFR',t in afr,'OIR',t in oir,'TCR',t in tcr, 'DR', t in lib.src('DR')[lib.src('DR').find('## D-48'):])
