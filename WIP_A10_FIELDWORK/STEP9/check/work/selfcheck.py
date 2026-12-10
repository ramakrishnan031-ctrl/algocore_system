# Checker's final self-check of the checked record: quotations, IDs, counts, forbidden content, structure, diff vs draft.
import sys,re,subprocess,difflib,collections;sys.path.insert(0,'.')
import lib
R=open(lib.REC,encoding='utf-8').read(); RL=R.split('\n')
D=open(lib.DRAFT,encoding='utf-8').read().split('\n')
out=[]
def p(*a): s=' '.join(str(x) for x in a); out.append(s); print(s)
# 1 structure
hr=[l for l in RL if l.startswith('#')]; hd=[l for l in D if l.startswith('#')]
p('HEADINGS: record',len(hr),'draft',len(hd),'identical' if hr==hd else 'DIFFER')
p('LINES: record',len(RL),'draft',len(D))
# 2 diff
sm=difflib.SequenceMatcher(a=D,b=RL,autojunk=False)
ch=[(t,i1+1,i2,j1+1,j2) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal']
p('CHANGED BLOCKS vs draft:',len(ch),[(t,a,b) for t,a,b,c,d in ch])
# 3 forbidden content
pats={'email':r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}','ipv4':r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b',
 'abs path':r'(?<![\w`])/(?:home|Users|root|mnt|tmp|var|opt|etc)/|[A-Za-z]:\\\\','AGREED in part':r'AGREED in part',
 'key/secret':r'BEGIN [A-Z ]*KEY|ssh-(?:rsa|ed25519)|S[H]A256:[A-Za-z0-9+/]{20,}|fingerprint|password\s*[=:]|api[_-]?key\s*[=:]|secret\s*[=:]',
 'forbidden files':r'accounts\.csv|\.env\b|\.local\.yaml|token[^ ]*\.json','http':r'https?://'}
for k,v in pats.items():
    m=[(i+1,x.group(0)) for i,l in enumerate(RL) for x in re.finditer(v,l,re.I if k!='AGREED in part' else 0)]
    p('FORBIDDEN',k,len(m),m[:5])
# personal names: capitalised words after which a surname-like word follows, excluding known vocabulary
caps=collections.Counter(re.findall(r'\b[A-Z][a-z]{2,}\b',R))
p('CAPITALISED WORDS (distinct):',len(caps))
p(' '.join(sorted(caps)))
# 4 content rules
for k,v in {'AGREED':r'\bAGREED\b','T1/T2 mentions':r'\bT[12]\b','recommend':r'recommend','requirement':r'requirement',
            'KNOWN DEFECT given':r'KNOWN DEFECTs? given','CLOSED':r'\bCLOSED\b','APPROVED':r'\bAPPROVED\b','RESOLVED':r'\bRESOLVED\b'}.items():
    m=[i+1 for i,l in enumerate(RL) if re.search(v,l)]
    p('TERM',k,len(m),m[:40])
# 5 counts: conflicting totals
for k,v in {'ISSUE 40':r'\b40 ISSUE|ISSUE 40\b','MATCH 47':r'\b47 MATCH|MATCH 47\b','UNKNOWN 5':r'\b5 UNKNOWN|UNKNOWN / NOT ESTABLISHED 5\b',
            '204':r'\b204\b','94 IDs':r'\b94\b','41 entries':r'\b41\b','140':r'\b140\b','26 + 6':r'26 \+ 6',
            'odd ISSUE counts':r'\b(?:39|41|42) ISSUE|ISSUE (?:39|41|42)\b','odd MATCH counts':r'\b(?:46|48) MATCH|MATCH (?:46|48)\b',
            'latent 23':r'"latent" 23|latent 23','KD given 2':r'KNOWN DEFECTs? given(?:,)? 2\b'}.items():
    m=[i+1 for i,l in enumerate(RL) if re.search(v,l)]
    p('COUNT',k,len(m),m[:30])
open('/home/claude/a10_fieldwork/STEP9/check/work/selfcheck_out.txt','w').write('\n'.join(out))
