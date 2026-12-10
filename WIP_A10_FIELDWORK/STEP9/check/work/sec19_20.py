import sys, re, collections
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
R = lib.rec(); E = lib.oir_entries(); O = lib.lines('OIR')
summ = {}
for l in O[5912:5956]:
    c = [x.strip() for x in l.strip().strip('|').split(' | ')]
    if c[0].startswith('A10-'): summ[c[0]] = c
s19 = [i for i,l in enumerate(R) if l.startswith('## 19.')][0]
s21 = [i for i,l in enumerate(R) if l.startswith('## 21.')][0]
for i in range(s19, s21):
    l = R[i]
    m = re.match(r'\| (A10-\d+) \| (.*?) \| (.*?) \| (.*) \|$', l)
    if not m: continue
    ent = m.group(1)
    if i < [j for j,x in enumerate(R) if x.startswith('## 20.')][0]:
        recs, st, na = m.group(2), m.group(3), m.group(4)
        ok1 = recs == summ[ent][1]
        ok2 = st in E[ent]['Status'][1] and E[ent]['Status'][1].startswith(st)
        ok3 = na == E[ent]['Next action'][1]
        if not (ok1 and ok2 and ok3): print('S19', i+1, ent, ok1, ok2, ok3)
    else:
        bi, fnd, tr = m.group(2), m.group(3), m.group(4)
        st = E[ent]['Status'][1]
        ok = ('Treatment: ' + tr) in st
        ok2 = fnd in summ[ent][1].split(' ')[0]
        if not (ok and ok2): print('S20', i+1, ent, ok, ok2)
# next action forms
ph = 'carried into the RECONCILED TOPIC RECORD (step 10) as unresolved (Document 05, sections 8, 11.2 and 11.3)'
forms = collections.Counter()
for e in sorted(E):
    na = E[e]['Next action'][1]
    if e != 'A10-41':
        if ph not in na: print('NA missing phrase', e)
        forms[re.sub(r'A10-\d+','',na)] += 1
print('next-action forms among A10-01..40:', len(forms))
for f,c in forms.items(): print(c, f[:160])
own = 'Rama answers and decides; Claude records. Topic: A10.'
print('owner 41?', sum(E[e]['Owner'][1]==own for e in E))
# entries whose status holds OPEN QUESTION in History or KNOWN DEFECT
q = [e for e in sorted(E) if re.search(r'History: OPEN QUESTION|KNOWN DEFECT[^:]*: OPEN QUESTION', E[e]['Status'][1])]
print(len(q), q)
