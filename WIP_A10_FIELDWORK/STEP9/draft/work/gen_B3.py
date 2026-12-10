import sys,re,json,collections
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT"); I=lines("IS"); oir=json.load(open("oir_entries.json"))
out=[]
# ---- 13
out+=["## 13. Intent-source conflicts",""]
out.append("FACT (AUDIT 3): the intent-sources file (`evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`) numbers 214 sources once each (IS-001 to IS-214): 51 cited by two or more parts, 37 by part AE only, 43 by part AS only, 22 by part AL only, 17 by part AX only, 41 first found at the parts' checks and 3 numbered at Claude's independent check; it sets out 28 conflicts between sources (IC-001 to IC-028), \"side by side, none chosen\", and 12 records of Rama's decisions and answers and legacy attributions to him (RS-01 to RS-12). Every source is an intent statement, HISTORICAL where dated, never proof of behaviour (AUDIT 3; 8.1; intent-sources file, sections 1 to 4).")
out.append("")
out.append("The rule applied to each conflict (intent-sources file, section 3; AUDIT 1.6): \"MATCH with a recorded conflict only where a later-dated source, or a source that names the earlier one, replaces the conflicting source (the A01 AUDIT section 1.6 rule, as the AUDIT's section 1.6 states it); otherwise the conflict is the basis of an ISSUE or is recorded unresolved.\" The 28 conflicts, copied by script from the intent-sources file, section 3 (its last two columns; the IS numbers of each side are in the file):")
out.append("")
out.append("| IC | What conflicts | Where recorded and how |")
out.append("|---|---|---|")
s,e=section_range(I,"## 3.")
n=0
for ln,c in table_rows(I,s,e)[1:]:
    out.append(f"| {c[0]} | {c[3]} | {c[4]} |"); n+=1
assert n==28
out.append("")
out.append("- Records point (not resolved here): IC-011's last cell, as committed, reads \"AE-36 (added at check: AE-M01): ISSUE (latent) proposed\", the same wording as AE-36's title and result field; AUDIT 14 and CD-11 give AE-36 no severity word and count it as an ISSUE (CD-6) (sections 9 and 22.1, P1).")
out.append("- **Rama's recorded intent** (intent-sources file, section 4; AUDIT 3): the project's records of Rama's decisions that state intent are only the scope and boundary decisions D-48, D-49 and D-44 P4 (RS-01 to RS-03); RS-04 and RS-05 are A07's records (A07 RS-24, applied to A10's rows only as INTERPRETATION; A07 RPQ-1, cited for A07 RP-09's post-fill side only); RS-06 to RS-09 are Open Issues Register entries of earlier topics (A09-23, A09-07, A04-26, A01-13) whose answers on the legacy system are recorded as OPEN or not remembered; RS-10 to RS-12 are legacy attributions to Rama in legacy files, HISTORICAL, \"not a project record of Rama's intent\" (RS-10). \"No part found a recorded statement of Rama's intent on the subjects of its records beyond these\" (intent-sources file, section 4). Section 17 sets out what the registers record of Rama's statements in A10's issue discussion.")
out.append("")
# ---- 14
out+=["## 14. The STUDY's draft questions and the AUDIT's questions",""]
out.append("FACT: the A10 STUDY has no section of draft questions for Rama: its section 1.8 maps the direction's questions to the STUDY sections that answer them, and its section 12 lists points for the AUDIT (STUDY 1.8, 12; step-9 results, C8 (c)). The AUDIT drafted twelve questions about intent in plain wording, \"not asked here\" (AUDIT 5.8, 6.8, 7.8, 8.8; repeated word for word in AUDIT 11, step-9 results, C4). Each was put to Rama in the issue discussion and answered OPEN (Open Issues Register, the entries named). The twelve, verbatim from the AUDIT (the markers that follow Q6 left out):")
out.append("")
Q=[(981,"A10-07","batch 2, item 1; two answer fields"),(982,"A10-06","batch 1, item 6"),(983,"A10-04","batch 1, item 4; two answer fields"),(984,"A10-03","batch 1, item 3"),(985,"A10-01","batch 1, item 1"),(986,"A10-02","batch 1, item 2"),(1481,"A10-17","batch 4, item 1"),(1482,"A10-23","batch 5, item 1"),(1880,"A10-32","batch 7, item 1"),(1881,"A10-33, A10-34","batch 7, item 2, asked once for AL-02 and AL-03"),(2143,"A10-27","batch 5, item 5"),(2144,"A10-41","batch 8, item 6; a question only, on the MATCH AX-06, no treatment")]
secmap={981:"5.8",982:"5.8",983:"5.8",984:"5.8",985:"5.8",986:"5.8",1481:"6.8",1482:"6.8",1880:"7.8",1881:"7.8",2143:"8.8",2144:"8.8"}
part={"5.8":"AE","6.8":"AS","7.8":"AL","8.8":"AX"}
for ln,ent,where in Q:
    l=L[ln-1]
    m=re.match(r"^- \*\*(.+?)\*\* ?(.*)$", l)
    lab,txt=m.groups()
    txt=re.sub(r" \(POINT FOR CLAUDE[^)]*\)$","",txt)
    lab=lab.rstrip(".:")
    first=ent.split(",")[0]
    st=oir[first]["Status"][1].split(". Treatment")[0]
    out.append(f"- **Part {part[secmap[ln]]}, {lab}** (AUDIT {secmap[ln]}, line {ln}): \"{txt}\" — {where} ({ent}); status: \"{st}\".")
out.append("")
out.append("- **Register wording (DISCREPANCY D1 of step 9; not resolved here).** Four Open Issues Register entries quote their question in words that differ from the AUDIT's while attributing the quoted text to the AUDIT: A10-03 (Q4) quotes \"Was a trade record meant to exist for an R:R refusal too, as for every other refusal?\"; A10-04 (Q3) says \"its question and source wording unchanged\" and gives two answer fields worded \"When the system could not obtain a current price, was the order meant to proceed without the slippage check, or should the order have been stopped until the check could be completed?\" and \"When the slippage check could not be completed, was the operator meant to be notified that the check had been skipped?\"; A10-06 (Q2) quotes \"The early build note said the order step should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. Was that early check still wanted?\"; A10-07 (Q1) splits the AUDIT's last sentence into two answer fields, \"its question and source wording unchanged\" (Open Issues Register A10-03, A10-04, A10-06, A10-07, \"Question or discrepancy\"; step-9 results, C4). The answers (OPEN) are not affected. Whether the four texts are the answer sheets' wording cannot be settled from the committed files (the sheets are not kept, D-17). This record quotes the AUDIT's wording above and puts the point to Rama in section 22.1 (P3).")
out.append("")
# ---- 15
out+=["## 15. Cross-topic handoffs","","### 15.1 The inherited items and the register entries that name A10",""]
inh=json.load(open("inherited.json"))
by=collections.OrderedDict()
for c in inh: by.setdefault(c[1],[]).append(c[0].split(" ",1)[1])
counts=", ".join(f"{t} {len(v)}" for t,v in by.items())
out.append(f"FACT (STUDY 9; AUDIT 2.4, 4; Topic Completion Register, entry A10, Scope and \"Open issues\"): A10 examined, at its own side, the 140 items that the approved records of A01 to A09 hand to A10 in their owner rows ({counts}), and the 26 + 6 Open Issues Register entries that name or mention A10. Every earlier ID, owner, result, classification, status and treatment is unchanged; nothing is transferred; no history question is put again (D-48; AUDIT 1.3, 4.3; step-9 results, C6: each of the 140 items is found in its owner's AUDIT at `0899107`).")
out.append("")
out.append("- **The 140 owner-row items** (AUDIT 2.4, by owner, in the order of the AUDIT's table; the disposing A10 part and record in AUDIT 2.4 and 4.1): "+"; ".join(f"{t} {', '.join(v)}" for t,v in by.items())+". By kind: \"112 by a record, 22 by a pointer, 6 inline\" (AUDIT 2.4). Each is counted once, in its originating topic (AUDIT 14).")
T=lines("TCR")[191]
m=re.search(r"Owner field names A10 \(([^)]*)\)", T); m2=re.search(r"mention A10 in other fields \(([^;]*);", T)
out.append(f"- **The 26 Open Issues Register entries whose Owner field names A10** ({m.group(1)}) and **the six that mention A10 in other fields** ({m2.group(1)}) (Topic Completion Register, entry A10, \"Open issues\"; AUDIT 4.2): each stays under its topic with its ID, owner, status and treatment unchanged; naming A10 transfers nothing; no history question is put again (AUDIT 4.3). The direction's eight included A03-51 and A08-36 in error (STUDY 1.5).")
out.append("- **The eleven D-49 items** (A05 IN-07; A04 CS-10, PR-10, PR-11, CG-02, CG-05, CG-06, CG-07; A09 PD-05, FL-09, FL-27) are A11 pointers, explained, with the owner text verbatim and the handoff point (P5-S001 or P5-S006); their owner rows stay as approved (D-49; AUDIT 1.3, 8.2.3; section 4.4).")
out.append("- **Facts that bear on another topic's record** (AUDIT 4.3): AL-12 on A09 RE-28 and A03 P-17; AX-01 on A04 CS-08's four conditions; AL-07 on A03 R-04: the other topic's record is not changed; the fact is handed off (section 15.2).")
out.append("")
out+=["### 15.2 A10 items handed to other topics",""]
out.append("FACT (AUDIT 10): each part's handoff rows (its section n.5) name the owner, the file and lines and what the owner is asked to examine at its own side; \"no receiving-side behaviour was audited\"; the parts' rows on other A10 parts are cross-references, not handoffs (AUDIT 10; 2.5). The receiving topics and the A10 records named (AUDIT 10, second column, copied by script; equal to the re-derivation from sections 5.5, 6.5, 7.5 and 8.5, step-9 results, C7; a record handed to several topics appears in each row):")
out.append("")
out.append("| Receiving topic | A10 records named in the parts' handoff rows (AUDIT 10, second column) | Records (count) | Rows added or extended at the checks (AUDIT 10, third column) |")
out.append("|---|---|---:|---|")
s,e=section_range(L,"## 10.")
for ln,c in table_rows(L,s,e)[1:]:
    recs=set(re.findall(r"(?:AE|AS|AL|AX)-\d+", c[1]))
    out.append(f"| {c[0]} | {c[1]} | {len(recs)} | {c[2]} |")
out.append("")
out.append("AUDIT 10 lists no handoff to A05, A08 or A16 to A18, or to A20. The additions made at the checks (AUDIT 10, last bullet; 1.5): AE-M01's handoffs to A12, A02 and A01 (AE-36); AS-M01, the ops dashboard's display of the declared `order_protocol` (A15; not counted); AL-M02's records for A03 and A09; AX-M01, A12's fallback read of A10's private `_fill_map`, and IA-P5-04's reader-side facts (A12).")
out.append("")
out.append("- **AL-M02** (CD-13; carried into this record as the AUDIT requires): \"after `commit_to_used` pops the reservation (FM L2206), a 'PENDING' trade (OP L1061-1065) is counted by neither the state-store floors nor the reservation term; unclassified and not counted on A10's side; a handoff to A03 (P-07, P-17) and A09 (RE-11, RE-28, Open Issues Register A09-07, OPEN; the question put to Rama does not mention PENDING_FILL, that premise being A09 RE-28's); surfaced at step 8 for Rama's awareness, not as a new history question and not re-asking A09-07; the owners examine it when opened under D-23, and any change to their records is theirs; their IDs, statuses, classifications and treatments are unchanged\" (AUDIT 15.2, CD-13; 10; 7.5; AL-12). DISCREPANCY D2 of step 9: no text of the A10 sections of the Audit Findings Register or the Open Issues Register mentions AL-M02, AL-12, A03 P-07 or P-17, A09 RE-11 or RE-28 or A09-07, so no committed record shows that it was surfaced at step 8 (step-9 results, C10). This record changes no A03 or A09 record; the point is put to Rama in section 22.1 (P4).")
out.append("- INTERPRETATION: for A01 to A09 the receiving records are approved and unchanged; for A11 onward, topics not yet opened (Topic Completion Register, \"Topics not yet opened\"), the handoffs are interface notes for those topics to examine when they are opened (D-23); nothing is reopened or transferred (AUDIT 4.3; 10).")
out.append("")
open("sec_B3.md","w").write("\n".join(out))
print("ok")
