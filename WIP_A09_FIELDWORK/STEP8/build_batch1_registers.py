#!/usr/bin/env python3
"""Build A09 step-8 batch-1 register changes in a prep copy of algocore_system (working file; never committed).
Usage: python3 -I build_batch1_registers.py <repo_root> <answer_sheet> <chatgpt_guide>"""
import re, sys

ROOT, SHEET, GUIDE = sys.argv[1], sys.argv[2], sys.argv[3]
TOPIC = 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION'
REG = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AUD = open(f'{ROOT}/{TOPIC}/A09_AUDIT_2026-12-06.md', encoding='utf-8').read()
ALINES = AUD.split('\n')
DATE = '07-Dec-2026'

def cell(s):
    return ' '.join(s.split()).replace('|', '\\|')

def short(s, n=420):
    s = ' '.join(s.split())
    if len(s) <= n:
        return s
    cut = s[:n]
    for sep in ('; ', '. ', ', '):
        k = cut.rfind(sep)
        if k > n * 0.45:
            return cut[:k + (1 if sep != ', ' else 0)].rstrip(',;') + ' (…)'
    return cut.rstrip() + ' (…)'

# ---------------------------------------------------------------- questions (answer sheet + ChatGPT guide)
sheet = open(SHEET, encoding='utf-8').read()
guide = open(GUIDE, encoding='utf-8').read()
items = {}
for blk in re.split(r'\n(?=[AB]\d+\. )', sheet):
    m = re.match(r'([AB]\d+)\. (.*)', blk)
    if not m:
        continue
    qid, title = m.group(1), m.group(2).strip()
    body = blk.split('\n', 1)[1] if '\n' in blk else ''
    body = re.split(r'\n\s*Your answer(?::| \()', body)[0]
    qpos = body.find('Question:')
    context = ' '.join(body[:qpos].split()) if qpos >= 0 else ''
    qlines = [x.strip() for x in body[qpos:].split('\n') if x.strip()] if qpos >= 0 else []
    question = ''
    for x in qlines:
        if re.match(r'[A-D]: ', x):
            question += ('; ' if question and not question.endswith('?') else ' ') + x
        else:
            question += (' ' if question else '') + x
    items[qid] = dict(title=title, context=context, question=question)
fsc = {}
for blk in re.split(r'\n(?=[AB]\d+\. )', guide):
    m = re.match(r'([AB]\d+)\. ', blk)
    f = re.search(r'Future-system consideration \(not a decision\):\s*(.*?)(?:\n\n|\Z)', blk, re.S)
    if m and f:
        fsc[m.group(1)] = ' '.join(f.group(1).split())

Q = [  # (qid, AUDIT records, question tag, owner topic note, kind)
 ('A1', 'PD-06 parts (i) and (iii)', 'KNOWN DEFECT reading (condition (d))', ['PD-06'], 'K'),
 ('A2', 'PD-11 part (i)', 'KNOWN DEFECT reading (condition (b))', ['PD-11'], 'K'),
 ('A3', 'PD-14 part (iii)', 'KNOWN DEFECT reading (conditions (a), (c), (d))', ['PD-14'], 'K'),
 ('A5', 'RE-03', 'KNOWN DEFECT reading (conditions (c), (d))', ['RE-03'], 'K'),
 ('A6', 'RE-04', 'KNOWN DEFECT reading (conditions (c), (d))', ['RE-04'], 'K'),
 ('A7', 'RE-15', 'KNOWN DEFECT reading (condition (d))', ['RE-15'], 'K'),
 ('A8', 'RE-28', 'KNOWN DEFECT reading (condition (c))', ['RE-28'], 'K'),
 ('A9', 'FL-01', 'KNOWN DEFECT reading (condition (d))', ['FL-01'], 'K'),
 ('A10', 'LR-06', 'KNOWN DEFECT reading (condition (d))', ['LR-06'], 'K'),
 ('A11', 'FL-03', 'KNOWN DEFECT reading (condition (d))', ['FL-03'], 'K'),
 ('A12', 'LR-17', 'KNOWN DEFECT reading (condition (a))', ['LR-17'], 'K'),
 ('A14', 'GA-01 part (iii)', 'KNOWN DEFECT reading (condition (c))', ['GA-01'], 'K'),
 ('B1', 'GA-07; A07-06 (as A07 handed it)', 'A09-Q-01, first part (history)', ['GA-07'], 'H'),
 ('B2', 'GA-02', 'A09-Q-01, second part', ['GA-02'], 'H'),
 ('B3', 'FL-12; FL-33 (MATCH); A03 P-28', 'A09-Q-02', ['FL-12'], 'H'),
 ('B4', 'GA-06; A03 H-49', 'A09-Q-03 (scope)', ['GA-06'], 'S'),
 ('B5', 'PS-08 (UNKNOWN part)', 'A09-Q-05', ['PS-08'], 'H'),
 ('B6', 'PS-05; A04 CS-07', 'A09-Q-06', ['PS-05'], 'H'),
 ('B7', 'RE-02 (and its KNOWN DEFECT reading, condition (d): the batch-1 cross-reference A4)', 'A09-Q-07', ['RE-02'], 'H'),
 ('B8', 'RE-23 (MATCH)', 'A09-Q-08, first part', [], 'H'),
 ('B9', 'RE-07; RE-23 (MATCH)', 'A09-Q-08, second part', ['RE-07'], 'H'),
 ('B10', 'GA-01 part (i) (and its KNOWN DEFECT reading, condition (d): the batch-1 cross-reference A13)', 'A09-Q-09', ['GA-01'], 'H'),
 ('B11', 'PD-10', 'A09-Q-10', ['PD-10'], 'H'),
 ('B12', "PD-11 (its UNKNOWN part)", 'A09-Q-11', ['PD-11'], 'H'),
 ('B13', 'FL-02', 'A09-Q-12', ['FL-02'], 'H'),
 ('B14', 'LR-01', 'A09-Q-13', ['LR-01'], 'H'),
 ('B15', 'GA-05', 'A09-Q-14', ['GA-05'], 'H'),
 ('B16', 'PS-14', 'PS-R1', ['PS-14'], 'H'),
 ('B17', 'PS-04', 'PS-R2', ['PS-04'], 'H'),
 ('B18', 'FL-20', 'FL-R1', ['FL-20'], 'H'),
 ('B19', 'GA-02 part (f)', 'GA-R1', ['GA-02'], 'H'),
 ('B20', 'IC-509, IC-528, IC-532 (the intent-sources file); A09-AP-73', 'ISB-R1', [], 'H'),
 ('B21', 'PS-13 point 5; IC-513; A09-U-10', 'ISB-R2', ['PS-13'], 'H'),
 ('B22', 'LR-11; IC-527', 'ISB-R3', ['LR-11'], 'H'),
 ('B23', 'RE-02, RE-19 (MATCH); IC-521; A09-U-01', 'ISB-R4 (a)', ['RE-02'], 'H'),
 ('B24', 'PD-11 part (ii); IC-009; RS-09', 'ISA-Q1 (records)', ['PD-11'], 'R'),
]
items['B2']['context'] = ("The governor, the performance allocator and the metrics script measure a strategy's daily result differently "
    "(the closed statuses counted, gross or net P&L, the day key, the window), so one day can read -135 in one place and -125 in "
    "another (B1). No legacy source establishes which P&L basis, day key, lookback window or population of trades the governor was meant "
    "to use; GA-02 records these measure points as UNKNOWN / NOT ESTABLISHED (with MATCH parts), and no defect is inferred.")
items['B24']['context'] += (" The option letter is not explained by any kept record (IC-009); PD-11 part (ii) rests on the answer as "
    "recorded (RS-09: repeat the circuit-proximity check on the fresh price before the order is placed, not the whole screening).")
THIRD = [("Your answer does not by itself change the topic index.",
          "The class is never constructed (unwired); A03 H-49 records its A09 / A18 ownership point as unresolved; the answer does not by "
          "itself change anything: the approved Master System Investigation Index and A03 H-49 stay unchanged."),
         ("Your recorded account speaks of", "Rama's recorded account speaks of"),
         ("(You answered on 24-Nov-2026", "(Rama answered on 24-Nov-2026"),
         ("Example: you start with Rs 1,00,000 and book Rs 2,000 profit by noon;", "Example: the day starts with Rs 1,00,000 and Rs 2,000 profit is booked by noon;"),
         ("matching your risk appetite", "matching Rama's risk appetite"),
         ("Your answer on the circuit-proximity check was recorded", "Rama's answer on the circuit-proximity check was recorded")]
for k in ('B4', 'B24'):  # ChatGPT's review of 07-Dec-2026: correct only A09-16 and A09-36 (and A09-14 above)
    for o, n in THIRD:
        items[k]['context'] = items[k]['context'].replace(o, n)
assert len(Q) == 36 and all(q[0] in items and q[0] in fsc for q in Q), 'missing items'
assert all(items[q[0]]['question'] and items[q[0]]['context'] for q in Q), [q[0] for q in Q if not (items[q[0]]['question'] and items[q[0]]['context'])]
ent = {q[0]: 'A09-%02d' % (i + 1) for i, q in enumerate(Q)}

RAISED = (f"{DATE} (A09 batch 1), after ChatGPT's reviews of the batch draft (Revision 2, PASS, {DATE}); Claude's neutral answer sheet "
          f"and ChatGPT's plain-English guide with its future-system considerations (separate, no answer preselected), {DATE}; Rama "
          f"answered in the ChatGPT chat on {DATE} (every question OPEN; ChatGPT's future-system considerations accepted as Phase 2 inputs), "
          f"and ChatGPT relayed his reply to Claude the same day; Claude's read-back was confirmed by Rama in the Claude chat on {DATE} "
          f"(\"Confirmed as written\"); none of these files kept, D-17.")
SCOPE = ("Accepted as an input for consideration in the authorised Phase 2 design work only: it creates no requirement, turns no legacy "
         "behaviour into a requirement, approves no V2 architecture, design, formula, threshold, configuration value, implementation or "
         "development, and amends neither the Master System Investigation Index nor any approved decision; at Phase 2 it is examined in "
         "context, challenged where appropriate and presented for Rama's decision.")

# ---------------------------------------------------------------- Open Issues Register section
oir_rows, oir_blocks = [], []
for i, (qid, recs, tag, _, kind) in enumerate(Q):
    e = ent[qid]
    it = items[qid]
    if kind == 'K':
        st = (f"KNOWN DEFECT reading: OPEN QUESTION (Rama answered OPEN on {DATE}); no KNOWN DEFECT given; the record's result, "
              f"classification and counts unchanged; treatment not yet raised (batches 2 to 8). New-system input: AGREED in part "
              f"(ChatGPT's future-system consideration, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its design details, "
              f"left for Phase 2). Not a V2 design decision.")
        short_st = (f"KNOWN DEFECT reading: OPEN QUESTION (Rama answered OPEN on {DATE}); new-system input: AGREED in part (the Phase 2 "
                    f"input as recorded); OPEN QUESTION in part (its design details)")
    else:
        lab = {'H': 'History / intent', 'S': 'Scope point', 'R': 'Records'}[kind]
        extra = {'S': " The approved Master System Investigation Index and A03 H-49 stay unchanged.",
                 'R': " RS-09 stands as recorded, its option letter unexplained (IC-009)."}.get(kind, '')
        if qid == 'B7':
            extra = " RE-02's KNOWN DEFECT reading (condition (d)) stays contested through this entry (the cross-reference A4; no separate entry)."
        if qid == 'B10':
            extra = " GA-01 part (i)'s KNOWN DEFECT reading (condition (d)) stays contested through this entry (the cross-reference A13; no separate entry)."
        st = (f"{lab}: OPEN QUESTION (Rama answered OPEN on {DATE}).{extra} New-system input: AGREED in part (ChatGPT's future-system "
              f"consideration, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (its design details, left for Phase 2). Not a "
              f"V2 design decision.")
        short_st = (f"{lab}: OPEN QUESTION (Rama answered OPEN on {DATE}); new-system input: AGREED in part (the Phase 2 input as "
                    f"recorded); OPEN QUESTION in part (its design details)")
    oir_rows.append(f"| {e} | {cell(recs)} ({tag}; batch-1 item {qid}) | {DATE}, batch 1; read-back confirmed | {short_st} |")
    title = it['title']
    blk = [f"### {e} — {qid}: {title}", "", "| Field | Entry |", "|---|---|",
           f"| Issue ID | {e} |", "| Topic | A09 |",
           f"| Question or discrepancy | {cell(it['question'])} |",
           f"| Evidence | AUDIT records {cell(recs)}: {cell(it['context'])} (Claude's answer sheet, in plain English; the records as committed at `1d6e62a`.) |",
           f"| Impact | No MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED count changes on any answer; no KNOWN DEFECT is given in A09 (15 records would carry one on a contested reading, the AUDIT, section 15 (c)). |",
           f"| Owner | Rama answers; Claude records. Topic: A09. |",
           f"| Raised with Rama | {RAISED} |",
           f"| Next action | None in the intent discussion; " + ("the reading is taken up again in the RECONCILED TOPIC RECORD (step 10)." if kind == 'K' else "carried to the RECONCILED TOPIC RECORD as OPEN.") + " |",
           f"| Status | {st} |",
           f"| Resolution | (1) FACT / HISTORICAL / UNKNOWN as in Evidence and the AUDIT records, unchanged. (2) Rama's answer about the legacy system: OPEN (\"I am not confirming a historical intention where I cannot establish it with sufficient certainty\"); no intent or historical event is inferred, including from his acceptance of the future-system consideration. (3) Future-system consideration accepted by Rama (ChatGPT's wording in its guide of {DATE}, item {qid}; a Phase 2 input, not a design decision): \"{cell(fsc[qid])}\" {SCOPE} |",
           ""]
    oir_blocks.append('\n'.join(blk))

OIR_SECTION = '\n'.join([
 "## A09 — Entry price, R:R, sizing, risk and capital allocation", "",
 f"**Source:** `A09_AUDIT_2026-12-06.md` (DRAFT, Revision 1; passed by ChatGPT's step-7 review of 06-Dec-2026, Document 04, section 4, step 7, after its review of the first version the same day had not passed it; committed at `1d6e62a`), with its evidence file `evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md`, and the STUDY (`A09_STUDY_2026-12-01.md`, Revision 1; committed at `14c9eaf`), all in `{TOPIC}/`. Section and record references below without a file name are to that AUDIT. 36 entries so far: A09-01 to A09-36 (batch 1, raised with Rama on {DATE}).",
 "",
 f"**Discussion:** in eight batches (Rama's decision of 06-Dec-2026): batch 1, the contested KNOWN DEFECT readings (the AUDIT, section 15 (c)) and the intent and records questions (section 14), with no treatment asked; batches 2 to 8, the ISSUE findings of parts PD, PS, RE, FL, LR, GA and XC, for treatment. Each batch is proposed by Claude, reviewed by ChatGPT before Rama sees it, and answered by Rama with no answer preselected; Rama's answer supplies intent or operational fact only, and the four-condition KNOWN DEFECT test is applied after it, unchanged, and reviewed by ChatGPT. Batch 1 asked 36 questions: 12 readings (A1 to A3, A5 to A12, A14; A4 and A13 are cross-references answered through B7 and B10, with no separate entry) and 24 intent and records questions (B1 to B24; A09-Q-01 and A09-Q-08 each asked in two parts). Not asked: A09-Q-04 (settled by D-44, P1 and P5); ISB-R4 (b) (answered by evidence, A02-01 (a)); ISB-R4 (c) (not a candidate, ChatGPT's review of the AUDIT's Revision 1); FL-13's and FL-15's condition (c), which follow A08-01; and the earlier entries A01-12, A08-29, A06-09, A05-55, A06 ET-05, RP-09 and A07-33. Rama answered every question OPEN; the three things are kept apart: historical intent, OPEN; future-system input, ChatGPT's 36 considerations accepted as Phase 2 inputs; approved future-system requirements, none.",
 "", "| Issue ID | AUDIT IDs | Raised with Rama | Status |", "|---|---|---|---|"] + oir_rows + [""] + oir_blocks)

# ---------------------------------------------------------------- Audit Findings Register section
ABBR = {}
for k, v in re.findall(r'\b([A-Z][A-Z0-9]{1,6})"? (?:is |= )?`([\w./-]+\.(?:py|yaml|md|sql|service|csv|sh|txt))`', AUD):
    ABBR.setdefault(k, v)
MAIN_FILE = {'PD': 'orders/price_math.py', 'PS': 'capital/position_sizer.py', 'RE': 'capital/risk_engine.py',
             'FL': 'capital/fund_manager.py', 'LR': 'capital/fund_manager.py', 'GA': 'capital/strategy_governor.py',
             'XC': 'config/system_config.yaml'}
SEC = {'PD': '5.3', 'PS': '6.3', 'RE': '7.3', 'FL': '8.3', 'LR': '9.3', 'GA': '10.3', 'XC': '11.3'}
def component(cp, part):
    best = None
    for m in re.finditer(r'`([\w./-]+\.(?:py|yaml|sql|service|csv|sh))`', cp):
        best = (m.start(), m.group(1)); break
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,6}) L\d', cp):
        if m.group(1) in ABBR and (best is None or m.start() < best[0]):
            best = (m.start(), ABBR[m.group(1)])
        break
    return best[1] if best else MAIN_FILE[part]
def field(body, start_line, label_re):
    lines = body.split('\n')
    for off, l in enumerate(lines):
        if re.match(r'- \*\*' + label_re, l):
            txt = re.sub(r'^- \*\*[^*]+\*\*(?: \(.*?\))?:\s*', '', l, count=1)
            if txt == l:
                txt = re.sub(r'^- \*\*[^*]+\*\*:?\s*', '', l, count=1)
            cont = []
            for l2 in lines[off + 1:]:
                if l2.startswith('- **') or not l2.strip():
                    break
                cont.append(l2.strip())
            if cont:
                txt = (txt + ' ' + ' '.join(cont)).strip()
            return txt, start_line + off
    return '', None

link = {}
for qid, recs, tag, ids, kind in Q:
    for r in ids:
        link.setdefault(r, []).append((ent[qid], qid, tag))
for r in ('FL-13', 'FL-15'):
    link.setdefault(r, [])

rows = []; counts = {'ISSUE': 0, 'UNKNOWN': 0}
for m in re.finditer(r'^#{5} ((PD|PS|RE|FL|LR|GA|XC)-\d+) — (.*?)$', AUD, re.M):
    rid, part, title = m.group(1), m.group(2), m.group(3)
    start = AUD[:m.start()].count('\n') + 1
    nxt = re.search(r'^#{2,5} ', AUD[m.end():], re.M)
    body = AUD[m.end(): m.end() + nxt.start()] if nxt else AUD[m.end():]
    bstart = start + 1
    res, rl = field(body, bstart, r'Result and classification')
    kind = 'ISSUE' if res.startswith('ISSUE') else 'UNKNOWN' if res.startswith('UNKNOWN') else None
    if kind is None:
        continue
    counts[kind] += 1
    vals = {}
    for key, lab in [('area', r'Area and flow'), ('cat', r'Issue category'), ('int', r'Intended behaviour'),
                     ('cp', r'Actual code path'), ('act', r'Actual behaviour and effective value'), ('ev', r'Evidence'),
                     ('sev', r'Severity or impact')]:
        txt, ln = field(body, bstart, lab)
        vals[key] = (txt, ln)
    def fc(key, n=420, line=True):
        txt, ln = vals[key]
        if not txt:
            return 'not stated as a separate field (see the AUDIT record)'
        return cell(short(txt, n)) + (f' (AUDIT line {ln})' if line and ln else '')
    lk = link.get(rid, [])
    if rid in ('FL-13', 'FL-15'):
        raised = ("Not yet raised: its KNOWN DEFECT reading (condition (c)) follows Open Issues A08-01 (OPEN) and was not re-asked in A09's "
                  "batch 1; treatment not yet raised (A09's issue discussion continues)")
    elif lk:
        refs = '; '.join(f"{e}, {tag}" for e, q, tag in lk)
        raised = (f"{DATE}, A09 issue discussion batch 1 ({refs}; answered OPEN; Open Issues Register); read-back confirmed by Rama on "
                  f"{DATE}; " + ("treatment not yet raised" if kind == 'ISSUE' else "no treatment (UNKNOWN / NOT ESTABLISHED)"))
    else:
        raised = "Not yet raised (A09's issue discussion continues)"
    treat = "pending (step 8, batches 2 to 8)" if kind == 'ISSUE' else "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)"
    status = "OPEN QUESTION" if kind == 'ISSUE' else "UNKNOWN / NOT ESTABLISHED (no treatment)"
    rows.append(f"| {rid} | `{component(vals['cp'][0], part)}` | {fc('area', 300, False)} | {cell(title)} | {fc('cat', 400, False)} | "
                f"{SEC[part]}, {rid} | {fc('int')} | {fc('cp', 300)} | {fc('act')} | {fc('ev', 300)} | {cell(short(res, 260))} (AUDIT line {rl}) | "
                f"{fc('sev')} | {raised} | {treat} | {status} |")
assert counts == {'ISSUE': 80, 'UNKNOWN': 19}, counts

AFR_SECTION = '\n'.join([
 "## A09 — Entry price, R:R, sizing, risk and capital allocation", "",
 f"**Source:** `A09_AUDIT_2026-12-06.md` (DRAFT, Revision 1; passed by ChatGPT's step-7 review of 06-Dec-2026, Document 04, section 4, step 7, after its review of the first version the same day had not passed it; committed at `1d6e62a`), with its evidence file `evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md`, and the STUDY (`A09_STUDY_2026-12-01.md`, Revision 1; committed at `14c9eaf`), all in `{TOPIC}/`. \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `1d6e62a`.",
 "",
 "**Entries:** 99, proposed: 80 ISSUE-category items and 19 UNKNOWN / NOT ESTABLISHED items, as classified in the AUDIT, sections 15 and 18; no KNOWN DEFECT is given; 15 records would carry one on a contested reading (the AUDIT, section 15 (c)), each reading OPEN (Open Issues Register A09-01 to A09-12, and A09-19 and A09-22 for RE-02 and GA-01 part (i); FL-13 and FL-15 follow A08-01). Where an A09 record is A09's side of an earlier topic's item, it is entered as an A09 entry, and the earlier item's classification, status and treatment stay its own topic's, unchanged. Not entered: the 80 MATCH items; the 10 records not counted (records observations, pointers and records points), which stay in the AUDIT.",
 "",
 f"**How this section is built:** as the A08 section, by program from the AUDIT's record blocks: the issue category is the AUDIT record's own; the component is the first legacy file named in the record's code path (written in full where the AUDIT uses a short name), or the part's main file where the record names none; the finding is the record's title; each field cell gives the opening of that field in the AUDIT's own words, shortened at a clause boundary where marked \"(…)\", with its AUDIT line; the classification gives the record's result and labels. It is added at A09's issue discussion, batch 1 (Rama's answers of {DATE}), for ChatGPT's review. Batch 1 raised the contested KNOWN DEFECT readings and the intent and records questions, all answered OPEN; no treatment was asked; every other entry is not yet raised; UNKNOWN / NOT ESTABLISHED items receive no treatment.",
 "", "### A09 treatment decisions", "",
 f"None yet. Batch 1 of A09's issue discussion (Document 04, section 4, step 8), {DATE}, asked no treatment: its answers and the future-system considerations Rama accepted are recorded in the Open Issues Register, A09-01 to A09-36. The 80 ISSUE findings' treatments are raised in batches 2 to 8 (parts PD, PS, RE, FL, LR, GA and XC), with the same options as A08 (T1, agree and carry forward as a Phase 2 input; T2, agree but do not carry forward; T3, leave the treatment OPEN).",
 "", "### A09 findings", "",
 "| Finding ID | Component | Area and flow | Finding | Issue category | AUDIT record | Intended behaviour and its source | Code path | Actual behaviour and effective value | Evidence | Classification | Severity or impact | Raised with Rama | Agreed treatment (Phase 2 input), or OPEN | Status |",
 "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"] + rows + [
 "", "### A09 counts", "", "| Result | Entries |", "|---|---|",
 "| ISSUE | 80 (KNOWN DEFECT: none given; 15 contested readings OPEN) |", "| UNKNOWN / NOT ESTABLISHED | 19 |", "| **Entries** | **99** |", ""])

# ---------------------------------------------------------------- write registers
def append_section(path, section, old_rh, new_rh):
    t = open(path, encoding='utf-8').read()
    assert t.count(old_rh) == 1, ('revision anchor', path)
    t = t.replace(old_rh, old_rh + ' ' + new_rh)
    t = t.rstrip('\n') + '\n\n' + section.rstrip('\n') + '\n'
    open(path, 'w', encoding='utf-8').write(t)

OIR = REG + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
AFR = REG + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
TCR = REG + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'
oir_t = open(OIR, encoding='utf-8').read()
old = re.search(r'Fifty-fourth version, 2026-11-30: .*?no answer or count changed\.', oir_t).group(0)
append_section(OIR, OIR_SECTION, old,
  f"Fifty-fifth version, 2026-12-07: A09 section added: A09-01 to A09-36 (A09's issue discussion, batch 1: twelve contested KNOWN DEFECT readings and 24 intent and records questions, every one answered OPEN by Rama on {DATE}; ChatGPT's 36 future-system considerations accepted by him as Phase 2 inputs, quoted in each entry; no requirement created), after the read-back Rama confirmed the same day; for ChatGPT's review; no other entry changed.")
afr_t = open(AFR, encoding='utf-8').read()
old = re.search(r'Forty-eighth version, 2026-11-30: .*?no treatment, classification or count changed\.', afr_t).group(0)
append_section(AFR, AFR_SECTION, old,
  f"Forty-ninth version, 2026-12-07: A09 section added at A09's issue discussion, batch 1 (Rama's answers of {DATE}): 99 entries (80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED; no KNOWN DEFECT given), built by program from the AUDIT committed at `1d6e62a`; treatments not yet raised (batches 2 to 8); for ChatGPT's review; no entry of A01 to A08 changed.")
t = open(TCR, encoding='utf-8').read()
old = re.search(r"Hundred-and-second version, 2026-12-06: .*?No other entry or topic changed\.", t).group(0)
t = t.replace(old, old + f" Hundred-and-third version, 2026-12-07: A09's issue discussion started (step 8): batch 1 of 8 (the contested KNOWN DEFECT readings and the intent and records questions) answered OPEN by Rama on {DATE}, with ChatGPT's future-system considerations accepted as Phase 2 inputs, and recorded (Open Issues Register A09-01 to A09-36; Audit Findings Register, A09 section, 99 entries); the publication reference adds the AUDIT; A09 stays IN PROGRESS. No other entry or topic changed.")
sec = t[t.index('## A09 —'):t.index('## Topics not yet opened')]
new = sec
o1 = "| Issues raised with Rama | None yet. |"
assert new.count(o1) == 1
new = new.replace(o1, f"| Issues raised with Rama | Batch 1, {DATE}: the twelve contested KNOWN DEFECT readings (PD-06, PD-11, PD-14, RE-03, RE-04, RE-15, RE-28, FL-01, LR-06, FL-03, LR-17, GA-01 part (iii); RE-02 and GA-01 part (i) through their intent questions) and 24 intent and records questions (A09-Q-01 in two parts, A09-Q-02, A09-Q-03, A09-Q-05 to A09-Q-07, A09-Q-08 in two parts, A09-Q-09 to A09-Q-14, PS-R1, PS-R2, FL-R1, GA-R1, ISB-R1 to ISB-R3, ISB-R4 (a) and ISA-Q1), all answered OPEN, with ChatGPT's future-system consideration accepted by Rama as a Phase 2 input for each; read-back confirmed by Rama the same day. No treatment raised yet (batches 2 to 8). |")
m1 = re.search(r"\| Open issues \| None yet for A09\. (.*?) \|\n", new)
assert m1
new = new.replace(m1.group(0), f"| Open issues | A09-01 to A09-36 (Open Issues Register; batch 1). {m1.group(1)} |\n")
o3 = "| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/` with the STUDY and its evidence. |"
assert new.count(o3) == 1
new = new.replace(o3, "| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/` with the STUDY and its evidence, and the AUDIT with its intent-sources evidence file. |")
t = t.replace(sec, new)
open(TCR, 'w', encoding='utf-8').write(t)
print('OIR entries', len(oir_rows), 'AFR rows', len(rows), counts)
