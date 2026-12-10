import sys, re
sys.path.insert(0, '/home/claude/a10_fieldwork/STEP9/check/work'); import lib
A = lib.lines('AUDIT'); R = lib.rec(); F = lib.lines('AFR'); O = lib.lines('OIR'); I = lib.lines('IS'); B = lib.blocks()
def cells(l):
    s = l.strip().strip('|'); out=[]; cur=''; i=0
    while i < len(s):
        if s[i]=='\\' and i+1<len(s) and s[i+1]=='|': cur+='|'; i+=2; continue
        if s[i]=='|': out.append(cur.strip()); cur=''
        else: cur+=s[i]
        i+=1
    out.append(cur.strip()); return out
# AFR header row to find column index
hdr = None
for i in range(1840,1900):
    if F[i].startswith('| ID') or F[i].startswith('| Finding ID') or F[i].startswith('| Audit ID'):
        hdr=(i+1,cells(F[i])); break
print('AFR header', hdr)
# section 12
for i,l in enumerate(R,1):
    m = re.match(r'- \*\*((?:AE|AS|AL|AX)-\d+)\*\* — (.*?) \(AUDIT line (\d+)\)\. What it concerns: (.*?)\. Raised with Rama \(Audit Findings Register line (\d+)\): "(.*)"\.$', l)
    if not m: continue
    rid, res, aln, what, fln, cell = m.groups(); aln=int(aln); fln=int(fln)
    ok_head = A[aln-1].startswith(f'##### {rid} ')
    title = re.match(r'##### \S+ — (.*)$', A[aln-1]).group(1)
    ok_what = title.startswith(what[:-4]) if what.endswith(' (…)') else (title==what)
    row = cells(F[fln-1])
    ok_row = row[0]==rid or rid in row[0]
    full = cell in row
    print(i, rid, 'head', ok_head, 'what', ok_what, 'afr row', ok_row, 'cell full-match', full)
    if not full:
        for c in row:
            if cell in c: print('   cell is part of:', c[:300])
    # result field
    rf=[x for x in B[rid][2] if x.startswith('- **Result and classification')][0]
    print('   result field opens:', re.sub(r'^- \*\*[^*]*\*\* ','',rf)[:80], '| rec:', res)
