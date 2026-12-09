import json,re,glob
src=open('/mnt/user-data/uploads/9b9c31b9-A10_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-08.txt',encoding='utf-8').read()
o=json.load(open('/home/claude/a10_fieldwork/opening/handoffs.json'))
R='/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
# results for items not in the Audit Findings Register (read from each AUDIT, checked by hand at 62d3e5e)
NOT_AFR={
'M-44':'MATCH; FACT (A01 AUDIT, item M-44)','L-44':'MATCH for the A02 part; FACT; consumer parts handed off (A02 AUDIT, item L-44)',
'V-31':'MATCH; FACT (A02 AUDIT)','OA-37':'MATCH; FACT (A04 AUDIT)','RD-34':'MATCH; FACT (A04 AUDIT)','CG-26':'MATCH; FACT (A04 AUDIT)',
'DC-17':'MATCH (the status filter); FACT; INTERPRETATION (A05 AUDIT)','EV-12':'MATCH (A06 AUDIT)','EV-18':'MATCH (the sequence) (A06 AUDIT)',
'ET-12':'MATCH; FACT (A06 AUDIT)','EG-24':'MATCH at the interface (A07 AUDIT)','RP-16':'MATCH; FACT; INTERPRETATION (A07 AUDIT)',
'XS-17':'records observation, not counted (A07 AUDIT, item XS-17; IC-011 OPEN QUESTION)','XS-19':"MATCH (A07's side) (A07 AUDIT)",
'XS-21':"MATCH (A07's side) (A07 AUDIT)",'RT-32':"MATCH (A08's side) (A08 AUDIT)",'PD-18':'MATCH (A09 AUDIT)','PD-25':'MATCH (A09 side) (A09 AUDIT)',
'PD-27':'MATCH (A09 side) (A09 AUDIT)','PD-31':'MATCH (A09 side) (A09 AUDIT)','RE-30':'MATCH (A09 side) (A09 AUDIT)',
'FL-25':'MATCH (A09 side of A09-AP-53) (A09 AUDIT)','FL-27':'MATCH (A09 sides) (A09 AUDIT)',
'LR-22':'records observation, not counted; changes no record (A09 AUDIT, item LR-22)'}
assert set(NOT_AFR)=={x['id'] for x in o if not x['in_afr']}
def short(s,n=140):
    s=s.strip()
    return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' (…)'
from collections import OrderedDict
by=OrderedDict()
for x in o: by.setdefault(x['topic'],[]).append(x)
L=[]
L.append("5. INHERITED HANDOFFS — TRACE, DO NOT REOPEN OR RECLASSIFY (REVISION 1)\n")
L.append("Authority: the A10 owner rows of the approved A01-A09 RECONCILED TOPIC RECORDS (algocore_system main `62d3e5e`) govern the inherited")
L.append("handoff IDs and count (Rama, 09-Dec-2026; ChatGPT's checkpoint review of 09-Dec-2026). Total 140 items: A01 7, A02 9, A03 10,")
L.append("A04 40, A05 12, A06 12, A07 7, A08 4, A09 39. IDs that a record only mentions in its boundary text are not A10 handoffs.\n")
L.append("Rules:")
L.append("- Each item keeps its original topic owner, ID, classification, status and treatment. A10 records its own side of each handoff only.")
L.append("- No approved A01-A09 record, owner field, register entry, classification, status or treatment is changed.")
L.append("- Earlier topics' Open Issues Register entries stay under their originating topics; naming A10 as an owner, or mentioning A10 in")
L.append("  another field, does not transfer them to A10.")
L.append("- Columns below: ID | classification (Audit Findings Register, shortened where marked (…); the AUDIT governs) | status | treatment.")
L.append("  Items not entered in the Audit Findings Register (MATCH items and records observations, under its \"Not entered\" rule) show")
L.append("  the AUDIT's own result instead, with status and treatment \"—\".\n")
for top,xs in by.items():
    rec=xs[0]['record']; sec=xs[0]['section']
    secno='section 15' if top=='A01' else 'section 15.2'
    L.append(f"{top} -> A10 ({len(xs)}): {rec}, {secno} (\"{sec}\"), owner row A10.")
    for x in xs:
        if x['in_afr']:
            L.append(f"  - {x['id']} | {short(x['classification'])} | {x['status']} | {x['treatment']}")
        else:
            L.append(f"  - {x['id']} | {NOT_AFR[x['id']]} | — | —")
    L.append("")
L.append("Open Issues Register entries that name A10 (they stay under their topics, unchanged): Owner field names A10 in 26: A01-13, A03-17,")
L.append("A03-30, A03-33, A03-34, A04-16, A04-17, A04-18, A04-25, A04-26, A04-27, A04-32, A04-33, A04-34, A05-02, A05-07, A05-11, A05-33,")
L.append("A05-34, A05-35, A05-37, A05-38, A05-43, A05-44, A05-45, A08-19; other fields mention A10 in 8: A03-51, A04-37, A08-36, A09-09,")
L.append("A09-23, A09-39, A09-44, A09-65.\n")
i=src.find('Additional A10-specific leads')
leads=src[i:src.find('6. EXCLUSIONS')]
sec5_old=src[src.find('5. INHERITED HANDOFFS'):src.find('6. EXCLUSIONS')]
new5="\n".join(L)+leads
hdr_old=src[:src.find('1. AUTHORITY')]
hdr_new=("A10 INVESTIGATION DIRECTION — REVISION 1\nOrder Creation, Placement and Entry Protocols\nIssued: 08-Dec-2026 (ChatGPT); Revision 1: 09-Dec-2026\n"
"Project: Trading_System-v2_redesign (algocore_system)\nPhase: Phase 1 — legacy-system study and audit only\nAuthority: Rama, Project Owner and Final Decision Maker\n\n"
"REVISION 1 NOTE\nPrepared by Claude on 09-Dec-2026 at Rama's instruction (his decision 1 of 09-Dec-2026), for ChatGPT's verification against\n"
"the approved records. Only section 5's inherited handoff list changes; every other section is ChatGPT's text of 08-Dec-2026, unchanged.\n"
"Rama's decisions of 09-Dec-2026 on the boundaries B1 and B2, the working method and the model/effort are recorded separately\n"
"(proposed Decision Register D-48) and are not part of this direction.\n\n")
out=hdr_new+src[len(hdr_old):].replace(sec5_old,new5)
open('/home/claude/a10_fieldwork/A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt','w',encoding='utf-8').write(out)
# check: unchanged outside section 5 and header
a=src[len(hdr_old):].replace(sec5_old,''); b=out[len(hdr_new):].replace(new5,'')
print('outside-sec5 identical:',a==b, 'items', sum(len(v) for v in by.values()))
