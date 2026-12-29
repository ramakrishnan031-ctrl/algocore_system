"""S3 check program (2026-12-29). Read-only: it opens files for reading only, writes nothing, starts no other
program, uses no network and touches no legacy source. It is written apart from the program that built the crosswalk
and reads the registers and topic records again itself.

Use:  python3 -I S3_CHECK_PROGRAM_2026-12-29.py <root of algocore_system> [<S3 folder>]
Without the second value the S3 folder is the one above this file's folder. The result goes to standard output.
"""
import collections
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
S3 = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent
REG = ROOT / 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS'
TOPICS = ROOT / 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION'
AFR = REG / 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = REG / 'OPEN_ISSUES_REGISTER_2026-11-05.md'
DOC = S3 / 'S3_KNOWN_ISSUES_AND_HISTORICAL_FINDINGS_2026-12-29.md'
CSVF = S3 / 'evidence/S3_RECONCILIATION_CROSSWALK_2026-12-29.csv'
MAN = S3 / 'evidence/S3_MANIFEST_2026-12-29.md'
T19 = [f'A{n:02d}' for n in range(1, 21) if n != 18]
FID = r'(?:C\d+[a-z]?\d?|[A-Z]{1,2}-\d+[a-z]?)'
csv.field_size_limit(10 ** 8)


def text(p):
    return p.read_text(encoding='utf-8')


def one(folder, pattern):
    hits = sorted(folder.glob(pattern))
    assert len(hits) == 1, (pattern, hits)
    return hits[0]


def cells(line):
    """cells of a table row; a vertical bar with a backslash before it stays in the cell"""
    out, cur, i, s = [], '', 0, line.strip()[1:]
    while i < len(s):
        if s[i] == '\\' and s[i + 1:i + 2] == '|':
            cur += '\\|'
            i += 2
        elif s[i] == '|':
            out.append(cur.strip())
            cur = ''
            i += 1
        else:
            cur += s[i]
            i += 1
    return out + ([cur.strip()] if cur.strip() else [])


def ranges(s):
    """write 'AB-01 to AB-03' out as single IDs"""
    return re.sub(r'\b([A-Z]\d\d|[A-Z]{1,2})-(\d+) to (?:\1-)?(\d+)\b',
                  lambda m: ', '.join(f'{m[1]}-{n:02d}' for n in range(int(m[2]), int(m[3]) + 1)), s)


def names(s, ident):
    return re.search(r'(?<![\w-])' + re.escape(ident) + r'(?![\w-])', ranges(s)) is not None


# ---------- sources, read again ----------
afr_lines, oir_lines = text(AFR).split('\n'), text(OIR).split('\n')
rtr_file = {t: one(TOPICS, f'{t}_*/{t}_RECONCILED_TOPIC_RECORD_*.md') for t in T19}
audit_file = {t: one(TOPICS, f'{t}_*/{t}_AUDIT_2*.md') for t in T19}
rtr = {t: text(p).split('\n') for t, p in rtr_file.items()}
audit = {t: text(p).split('\n') for t, p in audit_file.items()}


def read_afr():
    out, topic, head = collections.OrderedDict(), None, None
    for n, l in enumerate(afr_lines, 1):
        m = re.match(r'## (A\d\d) ', l)
        if m:
            topic, head = m[1], None
        if l.startswith('| Finding ID |'):
            head = cells(l)
        elif head and l.startswith('|') and not l.startswith('|---'):
            c = cells(l)
            assert len(c) == len(head), ('AFR cells', n)
            out[topic, c[0]] = (n, dict(zip(head, c)))
        elif head and not l.startswith('|'):
            head = None
    return out


def read_oir():
    out, cur, summ = collections.OrderedDict(), None, {}
    for n, l in enumerate(oir_lines, 1):
        m = re.match(r'### (A\d\d-\d\d) — (.*)$', l)
        if m:
            cur = m[1]
            out[cur] = dict(line=n, title=m[2], f={}, at={})
        elif l.startswith('#'):
            cur = None
        elif cur and l.startswith('| ') and not l.startswith('| Field'):
            k, _, v = l[2:].partition(' | ')
            v = v.rstrip()
            out[cur]['f'][k.strip()] = v[:-1].strip() if v.endswith('|') else v
            out[cur]['at'][k.strip()] = n
        m = re.match(r'\| (A\d\d-\d\d) \|', l)
        if m and m[1] not in summ:
            summ[m[1]] = l
    return out, summ


def sections(lines):
    s = {}
    for n, l in enumerate(lines, 1):
        m = re.match(r'## (\d+)\. ', l)
        if m:
            s[int(m[1])] = [n, len(lines)]
            if int(m[1]) - 1 in s:
                s[int(m[1]) - 1][1] = n - 1
    return s


A = read_afr()
O, OSUM = read_oir()
SEC = {t: sections(rtr[t]) for t in T19}
rows = list(csv.DictReader(CSVF.open(encoding='utf-8', newline='')))
doc = text(DOC)
F = 'FINDING'
E = 'OPEN ISSUES REGISTER ENTRY'
COPIED = [('classification', 'Classification'), ('statement', 'Finding'), ('evidence', 'Evidence'),
          ('audit_record', 'AUDIT record'), ('severity_or_impact', 'Severity or impact'),
          ('treatment', 'Agreed treatment (Phase 2 input), or OPEN'), ('status', 'Status'),
          ('raised_with_rama', 'Raised with Rama')]


def state_of(st):
    if st.startswith('AGREED in part'):
        return 'AGREED IN PART, OPEN IN PART'
    if re.match(r'(T[12] )?AGREED', st):
        return 'AGREED'
    if st.startswith('Covered'):
        return "COVERED BY AN EARLIER TOPIC'S TREATMENT"
    if st.startswith('OPEN'):
        return 'OPEN'
    if st.startswith('UNKNOWN'):
        return 'NO TREATMENT (UNKNOWN / NOT ESTABLISHED)'
    return '?'


# ---------- checks on the crosswalk; each returns a list of faults ----------
def c_ids(R):
    got = [(r['owner_topic'], r['record_id']) for r in R if r['record_type'] == F]
    bad = [('twice', k) for k, n in collections.Counter(got).items() if n > 1]
    return bad + [('only in the crosswalk', k) for k in set(got) - set(A)] + [('only in the AFR', k) for k in set(A) - set(got)]


def c_cells(R):
    bad = []
    for r in R:
        if r['record_type'] != F:
            continue
        k = (r['owner_topic'], r['record_id'])
        if k not in A:
            bad.append(('no AFR row', k))
            continue
        n, x = A[k]
        if str(n) != r['register_line']:
            bad.append(('line', k))
        bad += [(a, k) for a, b in COPIED if r[a] != x[b]]
        if r['result'] != ('ISSUE' if x['Classification'].startswith('ISSUE') else 'UNKNOWN / NOT ESTABLISHED'):
            bad.append(('result', k))
        # A01 C38a's concurrency part is the one row whose cell opens with MATCH (D-S3-01 of the document)
        want = 'MATCH; UNKNOWN / NOT ESTABLISHED' if k == ('A01', 'C38a (concurrency)') else 'UNKNOWN / NOT ESTABLISHED'
        if r['result'] != 'ISSUE' and not x['Classification'].startswith(want):
            bad.append(('opening of the classification', k))
        if r['treatment_state'] != state_of(x['Status']):
            bad.append(('treatment state', k))
        own = [] if k[0] < 'A07' or x[COPIED[5][1]].startswith('No A0') else sorted(set(re.findall(r'\bT[123]\b', x[COPIED[5][1]] + ' ' + x['Status'])))
        if r['treatment_code'] != ', '.join(own):
            bad.append(('treatment code', k))
        for col, word in (('label_fact', 'FACT'), ('label_unknown', 'UNKNOWN'), ('label_interpretation', 'INTERPRETATION'),
                          ('label_historical', 'HISTORICAL'), ('label_open_question', 'OPEN QUESTION')):
            if (r[col] == 'y') != (word in x['Classification']):
                bad.append((col, k))
    return bad


def c_record(R):
    bad = []
    for r in R:
        if r['record_type'] != F:
            continue
        t, n = r['owner_topic'], int(r['rtr_line'])
        want = 11 if r['result'] == 'ISSUE' else 12
        base = r['record_id'].split(' ')[0]
        if t not in SEC or int(r['rtr_section']) != want or not SEC[t][want][0] <= n <= SEC[t][want][1]:
            bad.append(('section', t, r['record_id']))
        elif not names(rtr[t][n - 1], base):
            bad.append(('the line does not name it', t, r['record_id'], n))
    return bad


def c_oir(R):
    got = {r['record_id']: r for r in R if r['record_type'] == E}
    bad = [('set', k) for k in set(got) ^ set(O)]
    for k, r in got.items():
        if k not in O:
            continue
        e = O[k]
        if r['register_line'] != str(e['line']) or r['statement'] != e['title'] or r['status'] != e['f'].get('Status'):
            bad.append(('line, title or status', k))
        if r['owner_topic'] != k[:3]:
            bad.append(('owner', k))
        if not names(rtr[k[:3]][int(r['rtr_line']) - 1], k):
            bad.append(('the record line does not name it', k))
        s = e['f'].get('Status', '')
        want = ('ANSWERED' if 'OPEN' not in s else 'OPEN')
        if not r['treatment_state'].startswith(want):
            bad.append(('state', k))
    return bad


def c_other(R):
    bad = []
    for r in R:
        if r['record_type'] in (F, E):
            continue
        t, n = r['owner_topic'], int(r['rtr_line'])
        if t not in SEC:
            bad.append(('topic', t))
            continue
        a, b = SEC[t][int(r['rtr_section'])]
        if not a <= n <= b or r['statement'].strip() != rtr[t][n - 1].strip():
            bad.append((r['record_type'], t, n))
        if r['record_type'] == 'ID NOT COUNTED':
            if (t, r['record_id']) in A or not names(rtr[t][n - 1], r['record_id']):
                bad.append(('not counted', t, r['record_id']))
    return bad


def c_kd(R):
    bad = []
    for r in R:
        if r['record_type'] != F:
            continue
        k, t, base = (r['owner_topic'], r['record_id']), r['owner_topic'], r['record_id'].split(' ')[0]
        c, p, src = r['classification'], r['kd_position'], r['kd_position_source']
        if p.startswith('GIVEN'):
            need = 'KNOWN DEFECT' if t == 'A01' else 'KNOWN DEFECT (provisional)'
            if need not in c + r['statement'] or (t != 'A01') != ('provisional' in p):
                bad.append(('given', k))
        m = re.search(r'section 10, L(\d+)', src)
        if m:
            a, b = SEC[t][10]
            line = rtr[t][int(m[1]) - 1]
            # A05 gives one line for all its other ISSUE findings, without their IDs
            group = t == 'A05' and p == 'NOT CONSIDERED' and line.startswith('- **Not considered:** in the other ISSUEs')
            if not a <= int(m[1]) <= b or not (group or names(line, base)):
                bad.append(('place in section 10', k))
        for n in re.findall(r'AUDIT L(\d+)', src):
            if 'KNOWN' not in audit[t][int(n) - 1]:
                bad.append(('place in the AUDIT', k, n))
        if p.startswith('NO KNOWN DEFECT WORDING') and 'KNOWN DEFECT' in c:
            bad.append(('wording exists in the row', k))
        if 'contested' in c.lower() and 'KNOWN DEFECT contested' in c and not p.startswith('CONTESTED'):
            bad.append(('contested', k))
        if not p.startswith('GIVEN'):
            for m in re.finditer(r'KNOWN DEFECT \(provisional\)', c):
                around = c[max(0, m.start() - 160):m.end() + 160]
                # a label that belongs to another topic's finding is named there and counted with that finding
                if not re.search(r'\b(?!' + t + r')A\d\d ' + FID, around) and not re.search(r'\b(no|not|none)\b[^.;]{0,40}$', c[:m.start()]):
                    bad.append(('label in the row', k))
    return bad


def c_scope(R):
    bad = [('topic', r['owner_topic'], r['record_id']) for r in R if r['owner_topic'] not in T19]
    bad += [('row number', r['row']) for n, r in enumerate(R, 1) if r['row'] != str(n)]
    return bad


TR = 'Agreed treatment (Phase 2 input), or OPEN'
BASE = {(t, i.split(' ')[0]) for t, i in A}
OWN = r'(?<![\w-])(' + FID + r')(?![\w-])'
XREF = r'\b(A\d\d) ((?:[A-Z]{1,2}-\d+[a-z]?|C\d+[a-z]?\d?))\b'
HISTSEC = {'CONFLICT BETWEEN INTENT SOURCES': 13, 'EXISTING TECHNICAL RECORDS CHECKED': 7, "RAMA'S STATEMENTS ON THE LEGACY SYSTEM": 17}


def squeeze(s):
    return re.sub(r'\s+', ' ', s)


def own_ids(s):
    """IDs of the topic itself in a text; 'A03 P-01' and a list after it belong to the other topic"""
    return ranges(re.sub(r'\bA\d\d [A-Z]{1,2}-?\d+[a-z]?(?:, [A-Z]{1,2}-\d+)*', '', s))


def entry_ids(s):
    return set(re.findall(r'\bA\d\d-\d\d\b', ranges(s)))


def table_head(lines, n):
    """header cells of the table that holds line n, or nothing"""
    k = n
    while k > 1 and lines[k - 2].startswith('|'):
        k -= 1
    return cells(lines[k - 1]) if lines[n - 1].startswith('|') and k < n else []


def c_rtrwords(R):
    """rtr_result_wording and rtr_owner_wording: the exact cell of the record's row under the heading 'Result…' or 'Owner…'; empty where the row has none"""
    bad = []
    for r in R:
        want = {'rtr_result_wording': '', 'rtr_owner_wording': ''}
        if r['record_type'] == F and r['owner_topic'] in SEC:
            L, n = rtr[r['owner_topic']], int(r['rtr_line'])
            head = table_head(L, n)
            if head:
                c = cells(L[n - 1])
                if c[0] != r['record_id']:
                    bad.append(('the row is that of another ID', r['owner_topic'], r['record_id']))
                for col, start in (('rtr_result_wording', 'Result'), ('rtr_owner_wording', 'Owner')):
                    want[col] = next((v for h, v in zip(head, c) if h.startswith(start)), '')
        bad += [(k, r['owner_topic'], r['record_id']) for k, v in want.items() if r[k] != v]
    return bad


def c_places(R):
    """rtr_other_lines: every place lies in the section it gives and names the finding or entry there"""
    bad = []
    for r in R:
        o = r['rtr_other_lines']
        got = re.findall(r'section (\d+) L(\d+)', o)
        if '; '.join(f'section {a} L{b}' for a, b in got) != o or (o and r['record_type'] not in (F, E)):
            bad.append(('form', r['row']))
        for a, b in got:
            t, n = r['owner_topic'], int(b)
            if t not in SEC or int(a) not in SEC[t] or not SEC[t][int(a)][0] <= n <= SEC[t][int(a)][1]:
                bad.append(('section', t, r['record_id'], a, b))
                continue
            line = rtr[t][n - 1]
            if not names(line if r['record_type'] == E else own_ids(line), r['record_id'].split(' ')[0]):
                bad.append(('not named there', t, r['record_id'], a, b))
        if r['record_type'] in (F, E) and r['owner_topic'] in SEC:
            a, b = SEC[r['owner_topic']].get(int(r['rtr_section']), (0, 0))
            if not a <= int(r['rtr_line']) <= b:
                bad.append(('main place', r['owner_topic'], r['record_id']))
    return bad


def record_at(t, n, base):
    """is line n of the AUDIT inside a record that is headed by this ID?"""
    own = re.compile(r'(?:#+ |- |\| )?\**' + re.escape(base) + r'\b(?!-)')
    other = re.compile(r'(?:#+ |\*\*(?:[A-Z]{1,2}-\d|C\d)|---$)')
    for k in range(n, 0, -1):
        if own.match(audit[t][k - 1]):
            return True
        if other.match(audit[t][k - 1]):
            return False
    return False


def c_auditlines(R):
    """each 'AUDIT line N' in a copied AFR cell lies in the AUDIT record of the finding (A09: one line higher, D-S3-07);
    each section number of the audit_record cell is a section of the AUDIT that holds the finding"""
    bad = []
    COUNT.clear()
    for r in R:
        t, i = r['owner_topic'], r['record_id']
        if r['record_type'] != F or t not in SEC:
            continue
        base = i.split(' ')[0]
        for col, _ in COPIED:
            for m in re.finditer(r'AUDIT lines? (\d+)((?:(?:, | to | and |; )\d+)*)', r[col]):
                for q in [m[1]] + re.findall(r'\d+', m[2]):
                    n = int(q) - (t == 'A09')
                    COUNT['AUDIT line numbers'] += 1
                    if not 0 < n <= len(audit[t]) or not record_at(t, n, base):
                        bad.append(('AUDIT line', t, i, col, q))
        for sec in re.findall(r'(?<![\w.-])(\d+(?:\.\d+)+)', r['audit_record']):
            COUNT['AUDIT section numbers'] += 1
            if not any(a == sec or a.startswith(sec + '.') for a in in_sections(t, base)):
                bad.append(('AUDIT section', t, i, sec))
    return bad


COUNT = collections.Counter()
ENCL = {}


def in_sections(t, base):
    """numbers of the AUDIT sections in which the ID is written"""
    if t not in ENCL:
        cur, where = '', collections.defaultdict(set)
        for l in audit[t]:
            m = re.match(r'#+ \**(\d+(?:\.\d+)*)\.? ', l)
            cur = m[1] if m else cur
            for x in re.findall(r'(?<![\w-])(' + FID + r')(?!\w)', l):
                where[x].add(cur)
        ENCL[t] = where
    return ENCL[t][base]


def c_kdwords(R):
    """kd_wording: each piece is copied exactly (white space apart) from the place that kd_position_source gives, and that place belongs to the finding"""
    bad = []
    for r in R:
        w, src, t, k = r['kd_wording'], r['kd_position_source'], r['owner_topic'], (r['owner_topic'], r['record_id'])
        if r['record_type'] != F:
            if w or src or r['kd_position']:
                bad.append(('not a finding', r['row']))
            continue
        base = r['record_id'].split(' ')[0]
        at = [int(n) for n in re.findall(r'AUDIT L(\d+)', src)]
        sec = re.search(r'section 10, L(\d+)', src)
        if t not in SEC:
            continue
        if at:
            pieces = w.split(' || ')
            if len(pieces) != len(at):
                bad.append(('number of pieces', k))
            for n, x in zip(at, pieces):
                if squeeze(x) not in squeeze('\n'.join(audit[t][max(0, n - 4):n + 8])) or 'KNOWN DEFECT' not in x:
                    bad.append(('not the words of the AUDIT', k, n))
                if not record_at(t, n, base):
                    bad.append(('another record of the AUDIT', k, n))
        elif sec:
            if not w or w not in rtr[t][int(sec[1]) - 1]:
                bad.append(('not the words of section 10', k))
        elif src == 'register row, Classification':
            if not w.startswith('KNOWN DEFECT') or w not in A.get(k, (0, {'Classification': ''}))[1]['Classification']:
                bad.append(('not the words of the row', k))
        elif src != '–' or w or 'KNOWN DEFECT' in A.get(k, (0, {'Classification': ''}))[1]['Classification']:
            bad.append(('no source given', k))
    return bad


def c_refs(R):
    """audit_record and raised_with_rama of an entry; related_register_entries, related_findings and cross_topic_references of every row: built again from the source and compared, both ways"""
    bad = []
    sumc = {k: cells(l) for k, l in OSUM.items()}
    text_of = {k: ranges(sumc[k][1] + ' ' + e['title']) for k, e in O.items()}
    byt = collections.defaultdict(list)
    for k in O:
        byt[k[:3]].append(k)
    for r in R:
        t, i, rt = r['owner_topic'], r['record_id'], r['record_type']
        want = dict(related_register_entries=set(), related_findings=[], cross_topic_references=set())
        if rt == F and (t, i) in A:
            x = A[t, i][1]
            base = i.split(' ')[0]
            rx = re.compile(r'(?<![\w-])' + re.escape(base) + r'(?![\w-])')
            want['related_register_entries'] = entry_ids(' '.join(x.values())) | {k for k in byt[t] if rx.search(text_of[k])}
            want['cross_topic_references'] = {f'{a} {b}' for a, b in re.findall(XREF, ' '.join(v for h, v in x.items() if h != 'Finding ID')) if a != t}
            if not re.search(r'(?<![\w-])' + re.escape(base) + r'(?!\w)', '\n'.join(audit[t])):
                bad.append(('no such record in the AUDIT', t, i))
        elif rt == E and i in O:
            want['related_findings'] = [m for m in dict.fromkeys(re.findall(OWN, text_of[i])) if (t, m) in A]
            if r['audit_record'] != sumc[i][1] or r['raised_with_rama'] != sumc[i][2]:
                bad.append(('summary cells', i))
        elif rt.startswith('HIST') and t in rtr:
            l = rtr[t][int(r['rtr_line']) - 1]
            want['related_register_entries'] = entry_ids(l)
            want['related_findings'] = [m for m in dict.fromkeys(re.findall(OWN, own_ids(l))) if (t, m) in A]
            want['cross_topic_references'] = {f'{a} {b}' for a, b in re.findall(XREF, l) if a != t}
        got = dict(related_register_entries=set(r['related_register_entries'].split()), related_findings=r['related_findings'].split(),
                   cross_topic_references={v for v in r['cross_topic_references'].split('; ') if v})
        bad += [(k, t, i or r['row']) for k in want if want[k] != got[k]]
    return bad


def c_groups(R):
    """treatment_group: the heading that the source itself gives"""
    bad = []
    table = {}
    for t in ('A11', 'A12', 'A13', 'A14', 'A16', 'A17', 'A20'):
        for n in range(SEC[t][18][0], SEC[t][18][1] + 1):
            l = rtr[t][n - 1]
            if re.match(r'\| (?:B\d\d-)?T?G\d+[a-z]? \| ', l):
                c = cells(l)
                table.setdefault((t, f'{c[0]}: {c[1]}'), ranges(' '.join(c[2:4])))
    for r in R:
        t, i, g = r['owner_topic'], r['record_id'], r['treatment_group']
        if r['record_type'] != F or r['result'] != 'ISSUE' or t not in SEC:
            if g:
                bad.append(('no group expected', t, i))
            continue
        if t < 'A09':
            l = rtr[t][int(r['rtr_line']) - 1]
            m = re.match(r'Batch (T\d), (.*)', g) if t == 'A02' else None
            ok = l.startswith('- **' + (m[2] if m else g)) and (not m or r['treatment'].startswith(f'Batch {m[1]} group {m[2][:2]} '))
        elif t in ('A09', 'A10', 'A15', 'A19'):
            e, _, title = g.partition(': ')
            ok = e in O and O[e]['title'].startswith(title) and names(O[e]['title'], i) and e in r['treatment']
        else:
            ok = (t, g) in table and names(table[t, g], i) and re.search(r'group ' + re.escape(g.split(':')[0]) + r'\b', r['treatment'])
        if not ok:
            bad.append((t, i, g[:60]))
    return bad


def c_diffref(R):
    """difference_ref: built again for every row from the condition that the document gives"""
    bad = []
    for r in R:
        t, i, w = r['owner_topic'], r['record_id'], []
        if r['record_type'] == F and (t, i) in A:
            x = A[t, i][1]
            w += ['D-S3-01'] if i == 'C38a (concurrency)' else []
            w += ['D-S3-02'] if 'Not yet' in x['Raised with Rama'] else []
            w += ['D-S3-03'] if not x['Classification'].startswith('ISSUE') and x[TR] == 'OPEN' else []
            w += ['D-S3-04'] if t == 'A07' and '"A07 treatment decisions", below' in x[TR] else []
            w += ['D-S3-07'] if t == 'A09' else []
        elif r['record_type'] == E and i in O:
            f = O[i]['f']
            w += ['D-S3-08'] if t == 'A06' and int(i[4:]) >= 14 and 'treatment round' in OSUM[i] and 'reatment round' not in f['Status'] else []
            w += ['D-S3-09'] if len(cells(oir_lines[O[i]['at']['Evidence'] - 1])) > 2 else []
        if r['difference_ref'].split() != w:
            bad.append((t, i, r['difference_ref'], w))
    return bad


def c_kinds(R):
    """historical rows: kind, form, name and labels follow from the section and the line; fixed cells; columns that stay empty"""
    bad = []
    for r in R:
        rt, k = r['record_type'], (r['owner_topic'], r['record_type'], r['rtr_line'])
        if r['register'] != {F: 'AFR', E: 'OIR'}.get(rt, ''):
            bad.append(('register', k))
        if rt.startswith('HIST'):
            l = r['statement']
            n = HISTSEC.get(rt.split(': ')[1])
            if (n and int(r['rtr_section']) != n) or (not n and ('HISTORICAL' not in l or int(r['rtr_section']) in (7, 9, 10, 11, 12, 13, 17))):
                bad.append(('kind', k))
            form = 'table row' if l.startswith('|') else 'bullet' if l.startswith('- ') else 'numbered item' if re.match(r'\d+\.', l) else 'paragraph'
            if r['result'] != form or (r['record_id'] and r['record_id'] != 'IC-01 to IC-76 (range only)' and r['record_id'] not in l):
                bad.append(('form or name', k))
            for col, word in (('label_fact', 'FACT'), ('label_unknown', 'UNKNOWN'), ('label_interpretation', 'INTERPRETATION'), ('label_historical', 'HISTORICAL'), ('label_open_question', 'OPEN QUESTION')):
                if (r[col] == 'y') != (word in l):
                    bad.append((col, k))
        if rt.startswith('MATCH') and (r['result'] != 'MATCH' or not re.search(rf"(?<!\d){r['record_id'].split()[0]}(?!\d)", r['statement'])):
            bad.append(('MATCH total', k))
        bad += [('must be empty', c, k) for c in EMPTY.get(rt.split(':')[0], ()) if r[c]]
    return bad


ALLC = list(rows[0])
USED = {F: set(ALLC) - {'related_findings'},
        E: {'row', 'record_type', 'owner_topic', 'record_id', 'result', 'register', 'register_line', 'rtr_section', 'rtr_line', 'rtr_other_lines', 'audit_record',
            'statement', 'treatment_state', 'status', 'raised_with_rama', 'related_findings', 'difference_ref'},
        'MATCH TOTAL (count only)': {'row', 'record_type', 'owner_topic', 'record_id', 'result', 'rtr_section', 'rtr_line', 'statement', 'status'},
        'ID NOT COUNTED': {'row', 'record_type', 'owner_topic', 'record_id', 'result', 'rtr_section', 'rtr_line', 'statement', 'status'},
        'HISTORICAL': {'row', 'record_type', 'owner_topic', 'record_id', 'result', 'rtr_section', 'rtr_line', 'statement', 'related_register_entries', 'related_findings',
                       'cross_topic_references', 'label_fact', 'label_unknown', 'label_interpretation', 'label_historical', 'label_open_question'}}
EMPTY = {k: [c for c in ALLC if c not in v] for k, v in USED.items()}


def md_table(title):
    """rows of the first table after a heading of the S3 document"""
    part = doc.split('\n' + title, 1)[1].split('\n')
    out, on = [], False
    for l in part:
        if l.startswith('|'):
            on = True
            out.append([re.sub(r'\*\*', '', x) for x in cells(l)])
        elif on:
            break
    return out[2:]


def num(s):
    return int(s.replace(',', ''))


def c_totals(R):
    bad = []
    fin = [r for r in R if r['record_type'] == F]
    ent = [r for r in R if r['record_type'] == E]
    match = {r['owner_topic']: num(r['record_id'].split()[0]) for r in R if r['record_type'].startswith('MATCH')}
    cnt = lambda L, t, k, v: sum(r[k] == v and (t == 'Total' or r['owner_topic'] == t) for r in L)
    for x in md_table('### 4.1'):
        t = x[0]
        i, u = cnt(fin, t, 'result', 'ISSUE'), cnt(fin, t, 'result', 'UNKNOWN / NOT ESTABLISHED')
        m = sum(match.values()) if t == 'Total' else match[t]
        o = len(ent) if t == 'Total' else sum(r['owner_topic'] == t for r in ent)
        if [num(v) for v in x[1:]] != [i, u, i + u, m, i + u + m - (t in ('A01', 'Total')), o]:
            bad.append(('4.1', t))
        if t != 'Total':
            line = ' '.join(rtr[t][SEC[t][9][0] - 1:SEC[t][9][1]]).replace(',', '')
            for v in (i, u - (t == 'A01'), m):
                if not re.search(rf'(?<!\d){v}(?!\d)', line):
                    bad.append(('4.1 against section 9 of the record', t, v))
    st = ['AGREED', 'AGREED IN PART, OPEN IN PART', 'OPEN', "COVERED BY AN EARLIER TOPIC'S TREATMENT", 'NO TREATMENT (UNKNOWN / NOT ESTABLISHED)']
    for x in md_table('### 4.2'):
        if [num(v) for v in x[1:]] != [cnt(fin, x[0], 'treatment_state', s) for s in st] + [cnt(fin, x[0], 'treatment_code', c) for c in ('T1', 'T2', 'T3')]:
            bad.append(('4.2', x[0]))
    kinds = ['HISTORY, INTENT OR OTHER QUESTION', 'KNOWN DEFECT READING OR LABEL', 'TREATMENT', 'PROCESS OR RECORDS POINT']
    for x in md_table('### 4.3'):
        t = x[0]
        L = [r for r in ent if t in ('Total', r['owner_topic'])]
        s = [r['treatment_state'] for r in L]
        if [num(v) for v in x[1:]] != [cnt(L, 'Total', 'result', k) for k in kinds] + [len(L), s.count('OPEN'), s.count('OPEN IN PART'), sum(v.startswith('ANSW') for v in s)]:
            bad.append(('4.3', t))
    pos = collections.Counter(r['kd_position'] for r in fin)
    t6 = {x[0]: num(x[1]) for x in md_table('## 6.')}
    if t6.pop('Total') != len(fin) or t6 != dict(pos):
        bad.append(('6', 'KNOWN DEFECT positions'))
    hist = collections.Counter((r['owner_topic'], r['record_type']) for r in R if r['record_type'].startswith('HIST'))
    for x in md_table('### 8.2'):
        if x[0] != 'Total':
            v = [num(x[2])] + [num(x[c].split(' ')[0]) for c in (3, 4, 5)]
            w = [sum(n for (t, k), n in hist.items() if t == x[0] and k.endswith(e)) for e in ('SOURCES', 'CHECKED', 'SYSTEM', 'PASSAGE')]
            if v != w:
                bad.append(('8.2', x[0]))
    types = collections.Counter(r['record_type'].split(':')[0] for r in R)
    x = {a[0]: num(a[1]) for a in md_table('**The crosswalk**')}
    if [x[k] for k in ('`FINDING`' if '`FINDING`' in x else 'FINDING', E, 'MATCH TOTAL (count only)', 'ID NOT COUNTED', 'HISTORICAL (four kinds)', 'All')] != [types[F], types[E], types['MATCH TOTAL (count only)'], types['ID NOT COUNTED'], types['HISTORICAL'], len(R)]:
        bad.append(('3', 'row types'))
    return bad


def c_lists(R):
    """section 5: every ISSUE once under its owner, with its group and treatment; the UNKNOWN list; 6.1, 6.2"""
    bad = []
    parts = re.split(r'\n### 5\.\d+ (A\d\d): ', '\n' + doc.split('\n## 5.')[1].split('\n## 6.')[0])
    got = dict(zip(parts[1::2], parts[2::2]))
    if list(got) != T19:
        return [('topics', list(got))]
    word = {'AGREED': 'AGREED', 'AGREED IN PART, OPEN IN PART': 'part AGREED, part OPEN', 'OPEN': 'OPEN', "COVERED BY AN EARLIER TOPIC'S TREATMENT": 'covered by an earlier topic'}
    for t, body in got.items():
        mine = {r['record_id']: r for r in R if r['record_type'] == F and r['owner_topic'] == t}
        seen = []
        for l in body.split('\n'):
            if l.startswith('| ') and not l.startswith('| Treatment group'):
                g, i, tr = cells(l)
                L = i.rsplit(' (', 1)[0].split(', ')
                if int(i.rsplit('(', 1)[1][:-1]) != len(L):
                    bad.append(('group count', t, g))
                for k in L:
                    seen.append(k)
                    r = mine.get(k)
                    if not r or r['treatment_group'] != g.replace('\\|', '|') or word.get(r['treatment_state'], '?') not in tr or (r['treatment_code'] and r['treatment_code'] not in tr):
                        bad.append(('group or treatment', t, k))
        if sorted(seen) != sorted(k for k, r in mine.items() if r['result'] == 'ISSUE'):
            bad.append(('ISSUE list', t))
        u = re.search(r'UNKNOWN / NOT ESTABLISHED \((\d+)\): (.*)\.\n', body)
        if u[2].split(', ') != [k for k, r in mine.items() if r['result'] != 'ISSUE'] or int(u[1]) != len(u[2].split(', ')):
            bad.append(('UNKNOWN list', t))
    for head, start in (('### 6.1', 'GIVEN'), ('### 6.2', 'CONTESTED')):
        want = [(r['owner_topic'], r['record_id'], 'L' + r['register_line']) for r in R if r['record_type'] == F and r['kd_position'].startswith(start)]
        if [(x[0], x[1], x[3]) for x in md_table(head)] != want:
            bad.append((head, 'list'))
    return bad


# ---------- checks on the sources and the package ----------
def s_status():
    return [t for t in T19 for p in (rtr, audit) if not any(l.startswith('**Status:** APPROVED') for l in p[t][:8])]


def s_extra():
    """an ID that heads a table row or list item of section 11 or 12 must be an AFR row of the topic or an ID that is not counted"""
    nc = {(r['owner_topic'], r['record_id']) for r in rows if r['record_type'] == 'ID NOT COUNTED'}
    base = {(t, i.split(' ')[0]) for t, i in A}
    bad = []
    for t in T19:
        for s in (11, 12):
            for n in range(SEC[t][s][0], SEC[t][s][1] + 1):
                m = re.match(r'(?:\| |- )\**(' + FID + r')\**(?= |,|:|\.|\()', rtr[t][n - 1])
                if m and (t, m[1]) not in base and (t, m[1]) not in nc:
                    bad.append((t, n, m[1]))
    return bad


def s_cross():
    base, bad, seen = {(t, i.split(' ')[0]) for t, i in A}, [], set()
    joined = {t: '\n'.join(audit[t]) for t in T19}
    for L in [afr_lines, oir_lines] + [rtr[t] for t in T19]:
        for l in L:
            seen |= set(re.findall(r'\b(A\d\d) ((?:[A-Z]{1,2}-\d\d|C\d+[a-z]?\d?))\b', l))
    for t, i in seen:
        if (t, i) not in base and (t not in joined or not re.search(r'(?<![\w-])' + re.escape(i) + r'(?!\w)', joined[t])):
            bad.append((t, i))
    m = re.search(r'by (\d+) different pairs', doc)
    return bad + ([('number in the document', len(seen))] if int(m[1]) != len(seen) else [])


def s_diff():
    """section 9 of the document: the differences that can be counted, counted again"""
    bad = []

    def want(name, got, exp):
        if got != exp:
            bad.append((name, got, exp))
    unk = {t: sum(k[0] == t and not x['Classification'].startswith('ISSUE') for k, (n, x) in A.items()) for t in T19}
    want('D-S3-01', (unk['A01'], ('A01', 'C38a (concurrency)') in A, 'UNKNOWN / NOT ESTABLISHED 4' in rtr['A01'][210]), (5, True, True))
    ny = collections.Counter(k[0] for k, (n, x) in A.items() if 'ot yet' in x['Raised with Rama'])
    want('D-S3-02', dict(ny), {'A02': 7, 'A03': 179, 'A04': 158, 'A05': 76})
    op = collections.Counter(k[0] for k, (n, x) in A.items() if not x['Classification'].startswith('ISSUE') and x[COPIED[5][1]] == 'OPEN')
    want('D-S3-03', dict(op), {'A03': 42, 'A04': 20, 'A05': 24})
    want('D-S3-04', (sum('"A07 treatment decisions", below' in x[COPIED[5][1]] for x in (v[1] for v in A.values())), afr_lines[1245]), (87, '### A07 treatment decisions'))
    have = {re.match(r'### (A\d\d)', l)[1] for l in afr_lines if re.match(r'### A\d\d counts', l)}
    want('D-S3-05', sorted(set(T19) - have), ['A02'])
    off = collections.Counter()
    for l in rtr['A11']:
        for a, f, n in re.findall(r'(A11-\d\d)(?:,| \() ?([A-Z][a-z][A-Za-z ]+?) ?\((?:OIR )?lines? (\d+)\)', l):
            off[O[a]['at'][f] - int(n)] += 1
    want('D-S3-06', dict(off), {2: 29})
    near = collections.Counter()
    plain = lambda s: re.sub(r'\W+', '', s)
    for (t, i), (n, x) in A.items():
        if t != 'A09':
            continue
        m = re.search(r'\(AUDIT line (\d+)\)', x['Severity or impact'])
        if m:
            key = plain(x['Severity or impact'].split('(AUDIT line')[0].split('(…)')[0])[:40]
            k = int(m[1])
            near[(key in plain(audit['A09'][k - 1]), key in plain(audit['A09'][k - 2]))] += 1
    want('D-S3-07', dict(near), {(False, True): 99})
    late = [k for k, e in O.items() if k[:3] == 'A06' and 14 <= int(k[4:]) <= 47 and 'treatment round' in OSUM[k] and 'reatment round' not in e['f']['Status'] and 'reatment round' in e['f']['Next action']]
    want('D-S3-08', (len(late), 'A06-37' in late, 'A06-45' in late), (32, False, False))
    want('D-S3-09', [len(cells(oir_lines[n - 1])) > 2 for n in (7935, 7965)], [True, True])
    want('D-S3-10', ['A06 ET-05, RP-09 and A07-33' in rtr['A09'][n - 1] for n in (610, 818)] + [('A07', 'RP-09') in A, ('A06', 'RP-09') in A], [True, True, True, False])
    want('D-S3-11', ['(DRAFT' in afr_lines[n - 1] for n in (27, 174)], [True, True])
    want('D-S3-15', [A['A02', i][1]['Intended behaviour and its source'] for i in ('T-21', 'F-25', 'F-26')], ['—'] * 3)
    want('no evidence cell', [k for k, (n, x) in A.items() if not x['Evidence']], [])
    return bad


def s_manifest():
    m = text(MAN)
    bad = []
    for name, h in re.findall(r'\| `([^`]+)` \|[^|]*\| `([0-9a-f]{64})` \|', m):
        p = ROOT / name if name.startswith('doc/') else S3 / name
        if name.endswith('S3_CHECK_RESULTS_2026-12-29.txt'):
            continue
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != h:
            bad.append(name)
    listed = set(re.findall(r'\| `([^`]+)` \|', m))
    need = [str(p.relative_to(ROOT)) for p in [AFR, OIR] + list(rtr_file.values()) + list(audit_file.values())]
    return bad + [n for n in need + [DOC.name, 'evidence/' + CSVF.name, 'evidence/' + Path(__file__).name] if n not in listed]


def s_safe():
    bad = []
    for p in (DOC, CSVF, MAN):
        s = text(p)
        for name, rx in (('e-mail address', r'[\w.+-]+@[\w-]+\.[A-Za-z]{2,}'), ('IP address', r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])'),
                         ('machine path', r'/(?:home|Users|root)/[\w.-]*|[A-Z]:\\\\?Users[\w.-]*')):
            bad += [(p.name, name, m) for m in sorted(set(re.findall(rx, s)))]
    return bad


COVERAGE = [
    ('row, record_type, owner_topic, record_id', 'findings and entries: the same set as the register; numbering; topics; a historical name stands in its line', '1, 4, 5, 7, 16'),
    ('result', 'findings: against the AFR; MATCH; form of a historical line. NOT VERIFIED: kind of an OIR entry, reason of an ID not counted (Claude\'s short words)', '2, 16'),
    ('register, register_line', 'exact line of the AFR row or OIR heading', '2, 4, 16'),
    ('rtr_section, rtr_line', 'the line lies in the section and names the finding, entry or ID, or equals the row', '3, 4, 5, 11'),
    ('rtr_other_lines', 'every place given lies in its section and names the finding or entry. NOT VERIFIED: that the list is complete (at most six places are given)', '11'),
    ('statement, classification, evidence, severity_or_impact, treatment, status', 'exact text of the AFR cells, and each AUDIT line number in them leads to the record of the finding; entries: title and Status field; other rows: exact record line. NOT VERIFIED: legacy file and line references inside the evidence text (no legacy source is opened); the fixed status words of uncounted rows', '2, 4, 5, 14'),
    ('audit_record, raised_with_rama', 'exact text of the AFR cells or of the OIR summary cells; findings: the section numbers in the cell lead to the finding in the AUDIT. NOT VERIFIED: section numbers inside the summary cell of an entry', '2, 12, 14'),
    ('rtr_result_wording, rtr_owner_wording', 'exact cell of the topic record row; empty where the record has no such column', '10'),
    ('kd_position', 'label and contested against the AFR; named in section 10 where that is the source. NOT VERIFIED: the choice of the other position words, which is Claude\'s reading of the source', '6'),
    ('kd_position_source, kd_wording', 'the place exists and belongs to the finding; the words are copied exactly from it, white space apart. NOT VERIFIED: that no further passage exists', '6, 13'),
    ('label_fact to label_open_question', 'the word stands in the classification or line, or does not', '2, 16'),
    ('treatment_code, treatment_state', 'built again from the treatment and status cells; an entry\'s state from the word OPEN in its status', '2, 4'),
    ('treatment_group', 'the heading in the topic record or the entry title, which names the finding', '15'),
    ('related_register_entries, related_findings, cross_topic_references', 'built again from the source text of the row, equal both ways', '12'),
    ('difference_ref', 'built again from the condition of each difference (D-S3-01 to -04 and -07 to -09; the others belong to no single row)', '17')]
CROSS = [('every AFR row stands once in the crosswalk, and no other finding', c_ids),
         ('result, wording, evidence, severity, treatment, status and line of every finding equal the AFR', c_cells),
         ('every finding is named at the cited line of section 11 or 12 of its topic record', c_record),
         ('every OIR entry stands once, with line, title, status and state, and is named at the cited record line', c_oir),
         ('MATCH totals, IDs not counted and historical rows equal the cited record lines', c_other),
         ('KNOWN DEFECT positions: labels agree with the AFR; cited places exist and name the finding or the term', c_kd),
         ('only the 19 topics occur (no A18); the row numbers run without a gap', c_scope),
         ('the totals of the document follow from the crosswalk, and ISSUE, UNKNOWN and MATCH stand in section 9 of the record', c_totals),
         ('the finding lists of sections 5, 6.1 and 6.2 equal the crosswalk', c_lists),
         ('the result and owner wording of the topic record equals its cell, and is empty where there is none', c_rtrwords),
         ('every further record place given lies in its section and names the finding or entry', c_places),
         ('AUDIT record cells, related entries, related findings and references to other topics equal the source, both ways', c_refs),
         ('the KNOWN DEFECT wording is copied exactly from the place given, and that place belongs to the finding', c_kdwords),
         ('the AUDIT lines and sections that the copied AFR cells cite lie in the record of the finding (A09 lines read one higher, D-S3-07)', c_auditlines),
         ('the treatment group is the heading of the source, and the source names the finding under it', c_groups),
         ('kinds, forms, labels and fixed cells of the other rows; unused columns are empty', c_kinds),
         ('the difference numbers stand on exactly the rows that meet their condition', c_diffref)]
SRC = [('the 19 topic records and their AUDITs have the status APPROVED', s_status),
       ('sections 11 and 12 of the records head no ID that is missing in the AFR', s_extra),
       ('every reference to a record of another topic in the AFR, the OIR and the records is found there', s_cross),
       ('the differences of section 9 that can be counted are found again (D-S3-01 to -11 and -15)', s_diff),
       ('the hashes of the manifest agree (sources and package; the results file is left out)', s_manifest),
       ('no e-mail address, IP address or personal machine path in the document, crosswalk and manifest', s_safe)]


def planted():
    """each planted error must be found by the check that is meant for it"""
    def change(fn, sel, **kv):
        n = next(n for n, r in enumerate(rows) if sel(r))
        return fn(rows[:n] + [dict(rows[n], **kv)] + rows[n + 1:])
    is_ = lambda t, i: (lambda r: r['record_type'] == F and (r['owner_topic'], r['record_id']) == (t, i))
    en = lambda i: (lambda r: r['record_id'] == i and r['record_type'] == E)
    pick = lambda t, i: next(r for r in rows if is_(t, i)(r))
    drop = [r for r in rows if not is_('A03', 'P-01')(r)]
    add = rows + [dict(rows[0], row=str(len(rows) + 1), owner_topic='A18', record_id='XX-01')]
    return [('a finding is missing', c_ids(drop)), ('an ID is changed', change(c_ids, is_('A04', 'RD-01'), record_id='RD-91')),
            ('an A18 finding is added', c_scope(add)), ('an owner is changed', change(c_ids, is_('A07', 'SX-10'), owner_topic='A08')),
            ('a classification is changed', change(c_cells, is_('A12', 'AM-08'), classification='ISSUE. FACT.')),
            ('a result is changed', change(c_cells, is_('A12', 'AM-10'), result='ISSUE')),
            ('a T3 treatment is shown as agreed', change(c_cells, is_('A09', 'PD-06'), treatment_state='AGREED')),
            ('a treatment code is changed', change(c_cells, is_('A15', 'TW-04'), treatment_code='T1')),
            ('a severity is changed', change(c_cells, is_('A02', 'T-01'), severity_or_impact='High')),
            ('a record line is wrong', change(c_record, is_('A10', 'AE-01'), rtr_line='340')),
            ('an OPEN entry is shown as answered', change(c_oir, en('A08-01'), treatment_state='ANSWERED')),
            ('a contested label is shown as considered', change(c_kd, is_('A20', 'TR-01'), kd_position='CONSIDERED, NOT GIVEN')),
            ('a label is given where none is', change(c_kd, is_('A20', 'TR-02'), kd_position='GIVEN (provisional)')),
            ('a historical line is changed', change(c_other, lambda r: r['record_type'].startswith('HIST'), statement='x')),
            ('a total no longer follows', change(c_totals, is_('A19', 'RU-01'), treatment_state='AGREED')),
            ('the result wording of a topic record is changed', change(c_rtrwords, is_('A16', 'CW-12'), rtr_result_wording='ISSUE (minor)')),
            ('the owner wording of a topic record is changed', change(c_rtrwords, is_('A14', 'JN-03'), rtr_owner_wording='A14')),
            ('a wording is given where the record has none', change(c_rtrwords, is_('A03', 'P-01'), rtr_result_wording='ISSUE')),
            ('a further record place is off by one line', change(c_places, is_('A17', 'SE-10'), rtr_other_lines='section 18 L531')),
            ('a further record place has the wrong section', change(c_places, is_('A16', 'JR-03'), rtr_other_lines='section 19 L530')),
            ('a word of an AUDIT passage is changed', change(c_kdwords, is_('A09', 'FL-09'), kd_wording=pick('A09', 'FL-09')['kd_wording'].replace('holds', 'fails', 1))),
            ('an AUDIT passage of another finding is given', change(c_kdwords, is_('A07', 'SX-05'), kd_wording=pick('A07', 'SX-04')['kd_wording'], kd_position_source=pick('A07', 'SX-04')['kd_position_source'])),
            ('a word of section 10 is changed', change(c_kdwords, is_('A12', 'EQ-21'), kd_wording='EQ-21 | another text')),
            ('the AUDIT record cell of an entry is changed', change(c_refs, en('A05-10'), audit_record='x')),
            ('the AUDIT record cell of a finding is changed', change(c_cells, is_('A05', 'LF-01'), audit_record='x')),
            ('an AUDIT line number leads to another record', change(c_auditlines, is_('A12', 'AM-08'), severity_or_impact='x (AUDIT line 100)')),
            ('an AUDIT section number is wrong', change(c_auditlines, is_('A12', 'AM-08'), audit_record='9.9, AM-08')),
            ('a related entry is missing', change(c_refs, is_('A09', 'PD-06'), related_register_entries='A09-01')),
            ('a related finding is added', change(c_refs, en('A09-38'), related_findings='PD-01 PD-02 PD-03')),
            ('a reference to another topic is changed', change(c_refs, is_('A17', 'DH-03'), cross_topic_references='A16 SD-07')),
            ('a related finding of a historical line is missing', change(c_refs, lambda r: r['record_type'].startswith('HIST') and r['related_findings'], related_findings='')),
            ('a treatment group is that of another finding', change(c_groups, is_('A11', 'FP-01'), treatment_group=pick('A11', 'FP-40')['treatment_group'])),
            ('a difference number is missing', change(c_diffref, is_('A03', 'H-18'), difference_ref='D-S3-02')),
            ('a historical line has the wrong kind', change(c_kinds, lambda r: r['record_type'].endswith('CHECKED'), record_type="HISTORICAL: RAMA'S STATEMENTS ON THE LEGACY SYSTEM"))]


def main():
    fails = 0
    c = collections.Counter(r['record_type'].split(':')[0] for r in rows)
    print('S3 check results, 2026-12-29')
    print('Program: evidence/S3_CHECK_PROGRAM_2026-12-29.py. Sources: algocore_system main at 9156b1af25b77a54623a2f73e29f511c77e04959.')
    print('Read: the AFR, the OIR, the 19 RECONCILED TOPIC RECORDS and the 19 AUDITs. No legacy source, no network, nothing written.\n')
    print('CHECKS')
    for n, (name, fn, arg) in enumerate([(a, b, (rows,)) for a, b in CROSS] + [(a, b, ()) for a, b in SRC], 1):
        bad = fn(*arg)
        fails += bool(bad)
        print(f'{n:2d}. {"PASS" if not bad else "FAIL"}  {name}')
        for z in bad[:15]:
            print('       ', z)
    print('\nPLANTED ERRORS (made in memory only; each must be found)')
    for n, (name, bad) in enumerate(planted(), 1):
        fails += not bad
        print(f'{n:2d}. {"FOUND" if bad else "NOT FOUND"}  {name}')
    cols = [c for a, _, _ in COVERAGE for c in (['label_fact', 'label_unknown', 'label_interpretation', 'label_historical', 'label_open_question'] if a.startswith('label_') else a.split(', '))]
    fails += sorted(cols) != sorted(ALLC)
    print(f'\nCOVERAGE OF THE {len(ALLC)} COLUMNS OF THE CROSSWALK ({"complete" if sorted(cols) == sorted(ALLC) else "NOT COMPLETE"}): column; what is checked, and what is not; check number')
    for a, b, n in COVERAGE:
        print(f'- {a}: {b}. [{n}]')
    fin = [r for r in rows if r['record_type'] == F]
    print('\nTOTALS')
    print(f'Crosswalk rows: {len(rows)}: ' + '; '.join(f'{k} {v}' for k, v in c.items()))
    for title, key, L in (('Findings by result', 'result', fin), ('Findings by treatment state', 'treatment_state', fin), ('Findings by treatment code', 'treatment_code', fin),
                          ('Findings by KNOWN DEFECT position', 'kd_position', fin), ('OIR entries by state', 'treatment_state', [r for r in rows if r['record_type'] == E]),
                          ('Historical lines by kind', 'record_type', [r for r in rows if r['record_type'].startswith('HIST')])):
        print(f'{title}: ' + '; '.join(f'{k or "(none)"} {v}' for k, v in collections.Counter(r[key] for r in L).most_common()))
    c_auditlines(rows)
    print('References followed into the AUDITs (check 14): ' + '; '.join(f'{k} {v}' for k, v in COUNT.items()))
    print(f"Further record places followed (check 11): {sum(r['rtr_other_lines'].count(' L') for r in rows)}")
    print('\nWARNINGS: the 15 differences and observations of section 9 of the document. They are in the sources and are left as they are.')
    print('\nLIMITATIONS')
    print('- The checks compare IDs, places, cells and totals. They do not judge whether two different sentences mean the same.')
    print('- Not independently verified, as the coverage list says: the kind of an OIR entry; the short reason of an ID not counted and the fixed status words of uncounted rows;')
    print('  the choice of KNOWN DEFECT position words other than given and contested; section numbers inside the summary cell of an OIR entry; legacy file and line')
    print('  references inside the copied evidence text; that the lists of further record places and of KNOWN DEFECT passages are complete.')
    print('- treatment_state is a grouping made for S3, from the opening of the Status cell.')
    print('- A05 states "not considered" once for all its other ISSUE findings (record L303), so 63 findings are not named there one by one.')
    print('- D-S3-12, -13 and -14 of the document are not counted again here.')
    print('- The hash of this results file stands in the manifest and is not tested by the program.')
    print(f'\nRESULT: {"ALL CHECKS PASS" if not fails else str(fails) + " FAILED"}')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
