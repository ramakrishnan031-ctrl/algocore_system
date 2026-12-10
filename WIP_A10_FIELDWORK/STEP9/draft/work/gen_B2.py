import sys,re,json
sys.path.insert(0,"/home/claude/a10_fieldwork/STEP9/draft/work")
from lib import *
L=lines("AUDIT"); R=audit_records(L)
s11=json.load(open("sec11.json")); amap=json.load(open("afr_map.json"))
AF=lines("AFR"); rows={c[0]:(ln,c) for ln,c in table_rows(AF,1845,1891)[1:]}
def short(t, n=170):
    if len(t)<=n: return t
    cut=max(t.rfind("; ",0,n), t.rfind(", ",0,n))
    if cut<60: cut=t.rfind(" ",0,n)
    return t[:cut]+" (…)"
parts=[("AE","entry handoff and order construction","5.3","11.1"),("AS","protocols, entry engines and broker submission","6.3","11.2"),("AL","acknowledgement, fill and entry lifecycle","7.3","11.3"),("AX","cross-cutting: boundary map, configuration, concurrency and restart","8.3","11.4")]
unk={"AE-15","AS-13","AS-14","AL-10","AX-03"}
out=["## 11. The ISSUEs, by part",""]
out.append("Forty ISSUE records (AUDIT 11; 14). Each table gives the record's result exactly as AUDIT 11 heads it (severity words and latent labels unchanged; the markers \"(POINT FOR CLAUDE, ...)\" and \"(CONFLICT, ...)\" left out), its title in the AUDIT's own words (shortened at a clause boundary where marked \"(…)\", by script) and the batch, item and Open Issues Register entry under which it was raised (Audit Findings Register, A10 treatment decisions; Open Issues Register, A10 entries). The full record (area and flow, issue category, intended behaviour and source, code path, actual behaviour and effective value, evidence, KNOWN DEFECT statement, severity or impact with its basis, owner, cross-references and Rama field) is in the AUDIT section named, and the register row carries the opening of each field with its AUDIT line. Each Open Issues Register entry records \"the finding's result, classification, severity words and latent labels as in the AUDIT\" (its Resolution, point (1)). Every treatment is T3, OPEN (Part C, section 18; Part D, section 20).")
out.append("")
out.append("FACT (by script, for this record): for 38 of the 40 ISSUE records the result as AUDIT 11 heads it is the opening of the record's own result field. The two exceptions are AE-16 and AE-36: AUDIT 11.1 heads them with \"no severity word: Claude's independent check, CD-11\", while their result fields open \"ISSUE (latent), with MATCH parts\" (AE-16, AUDIT line 890) and \"ISSUE (latent)\" (AE-36, AUDIT line 904), and their titles, given in full below, keep \"(latent; ...)\"; the difference is stated in section 9 and put to Rama in section 22.1 (P1), and this record changes neither wording.")
out.append("")
cnt={}
for p,name,sec,s11sec in parts:
    ids=[k for k in s11 if k.startswith(p+"-") and k not in unk]
    cnt[p]=len(ids)
    out.append(f"**Part {p} — {name} (AUDIT {sec}; {len(ids)} ISSUE).**")
    out.append("")
    out.append(f"| Record | Result, as headed in AUDIT {s11sec} | Finding (the record's title, shortened where marked \"(…)\") | Batch, item (entry) |")
    out.append("|---|---|---|---|")
    for k in ids:
        b,i,e=amap[k]
        out.append(f"| {k} | {s11[k]['res']} | {R[k]['title'] if k in ('AE-16','AE-36') else short(R[k]['title'])} | {b}, {i} ({e}) |")
    out.append("")
out.append("FACT (Audit Findings Register, A10 treatment decisions; Open Issues Register, A10 entries): batch 1 raised AE-16, AE-36, AE-11, AE-06, AE-12 and AE-05 (A10-01 to A10-06); batch 2 AE-03, AE-04, AE-02, AE-13 and AE-14 (A10-07 to A10-11); batch 3 AE-01, AE-07, AE-08, AE-10 and AE-09 (A10-12 to A10-16); batch 4 AS-01, AS-04, AS-05, AS-12, AS-15 and AL-05 (A10-17 to A10-22); batch 5 AS-07, AS-06, AS-10, AS-03 and AX-01 (A10-23 to A10-27); batch 6 AS-08, AS-02, AS-09 and AS-11 (A10-28 to A10-31); batch 7 AL-01, AL-02, AL-03 and AX-02 (A10-32 to A10-35); batch 8 AL-07, AL-08, AL-04, AL-06 and AL-09 (A10-36 to A10-40), with part AX's question Q2 on the MATCH AX-06 (A10-41) (step-9 results, C2).")
out.append("")
# section 12
out.append("## 12. UNKNOWN / NOT ESTABLISHED items")
out.append("")
out.append("Five records (AUDIT 14; Audit Findings Register, A10 \"Entries\" line): runtime evidence that does not survive in the material read; each disposes of STUDY UNKNOWN items (section 8). None has a treatment: each register row reads \"None (UNKNOWN / NOT ESTABLISHED items receive no treatment)\" in its treatment cell and \"UNKNOWN / NOT ESTABLISHED (no treatment)\" in its Status cell. None was raised in the issue discussion; their \"Raised with Rama\" cells were worded at `0899107` (Audit Findings Register; step-9 results, C1). The cells are quoted in full, verbatim:")
out.append("")
for k in ["AE-15","AS-13","AS-14","AL-10","AX-03"]:
    ln,c=rows[k]
    out.append(f"- **{k}** — {s11[k]['res']} (AUDIT line {R[k]['line']}). What it concerns: {short(R[k]['title'],220)}. Raised with Rama (Audit Findings Register line {ln}): \"{c[12]}\".")
out.append("")
out.append("FACT: what would settle each item is stated in its record (section 8 above; for AS-14, its \"Settling evidence\"); \"No production database, log, configuration snapshot, broker record or thread dump of the legacy period was examined by any part\" (AUDIT 1.9; Document 06, section 4.2).")
out.append("")
open("sec_B2.md","w").write("\n".join(out))
print(cnt, sum(cnt.values()))
