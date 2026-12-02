import re,csv,collections,sys
TD="doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION"
S=open(f"{TD}/A09_STUDY_2026-12-01.md",encoding="utf-8").read().split("\n")
H=open(f"{TD}/evidence/A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md",encoding="utf-8").read().split("\n")
PART={"P01":"PD","P02":"PS","P03":"RE","P04":"FL","P05":"LR","P06":"GA","P07":"XC"}
norm=lambda s:re.sub(r"\s+"," ",s).strip()
pof=lambda t:re.findall(r"(P0[1-7])-S\d{3}",t)
def owner(cited,primary=None):
    if primary:
        p=pof(primary)
        if p: return PART[p[0]]
    c=collections.Counter(cited)
    if not c: return None
    top=max(c.values())
    for x in cited:
        if c[x]==top: return PART[x]
rows=[]
def add(g,i,t,o,cross,st,note=""):
    o=o or "UNALLOCATED"
    rows.append([g,i,norm(t),o,";".join(sorted(set(cross)-{o})),norm(st),norm(note)])
def cells(l): return [x.strip() for x in l.strip().strip("|").split("|")]
for l in S:
    if re.match(r"^\| A09-AP-\d\d \|",l):
        c=cells(l); cit=pof(c[2]); add("AP",c[0],c[1],owner(cit),[PART[x] for x in cit],"in scope","STUDY 15.1; owner topics as written: "+c[3])
    elif re.match(r"^\| A09-U-\d\d \|",l):
        c=cells(l); cit=pof(c[2]); add("U",c[0],c[1],owner(cit),[PART[x] for x in cit],"in scope (carried as UNKNOWN unless evidence is found)","STUDY 15.2; evidence that would settle it: "+(c[3] if len(c)>3 else ""))
    elif re.match(r"^\| A09-Q-\d\d \|",l):
        c=cells(l); cit=pof(" ".join(c[2:])); add("Q",c[0],c[1],owner(cit),[PART[x] for x in cit],"draft question; not asked before ChatGPT's AUDIT review","STUDY 16")
sec=None
for l in H:
    if l.startswith("## 2"): sec="INH"
    elif l.startswith("## 3"): sec="OIR"
    elif l.startswith("### 4.1") or l.startswith("### 4.2"): sec="REL"
    elif l.startswith("## 5"): sec=None
    if not l.startswith("| ") or re.match(r"^\| (Item|Record|Entry|Open Issues|-)",l) or l.startswith("|---"): continue
    c=cells(l)
    if sec=="INH":
        cit=pof(" ".join(c[2:])); add("INH",c[0],"owner row "+c[1],owner(cit,c[2]),[PART[x] for x in cit],"in scope (A09 side only; ID, owner, classification, treatment and status unchanged)")
    elif sec=="OIR":
        cit=pof(" ".join(c[1:])); add("OIR",c[0],c[1] if len(c)>1 else "",owner(cit),[PART[x] for x in cit],"in scope (A09 side only; entry unchanged)")
    elif sec=="REL":
        rid=c[0]; cit=pof(" ".join(c[2:])); o=owner(cit,c[3] if len(c)>3 else None) if cit else "XC"
        st="related record (not handed off; A09 side recorded in the owning part)" if cit else "context only (owner as written: %s)"%norm(c[1])
        ids=[]
        m=re.match(r"^(A0\d) (P-16), (P-17), (P-19), (P-24)$",rid)
        if m: ids=[f"{m.group(1)} {x}" for x in m.groups()[1:]]
        elif rid=="A07 IC-011 and XS-17": ids=["A07 IC-011","A07 XS-17"]
        elif rid.startswith("A06-08 and D-38"):
            add("REL","D-38",c[1],o,[PART[x] for x in cit],"context only (Decision Register decision; owner: Rama's decision, A06/A07 boundary)","decides Open Issues entry A06-08, which is counted once in group OIR (cite only); not counted again here")
            continue
        else: ids=[rid]
        for i in ids:
            add("REL",i,c[1],o,[PART[x] for x in cit],st,("split from the combined row '%s'"%rid) if len(ids)>1 else "")
fix={"A09-U-34":("XC","assigned by rule: rests only on inventory statement INV-S10 (no part statement); the evidence that would settle it (a history clone; A17's deployment records) is outside A09; expected to stay UNKNOWN")}
for r in rows:
    if r[1] in fix: r[3],r[6]=fix[r[1]][0],(r[6]+"; " if r[6] else "")+fix[r[1]][1]
    if r[0]=="OIR" and r[1]=="A06-08": r[5]="cite only (decided by Rama, D-38); entry unchanged"
    if r[0]=="OIR" and r[1] in("A07-33","A07-02"): r[5]="cite only (A07's own entry; A07-33 names A09 outside its Owner field, A07-02's Owner names A07 only); entry unchanged"
    if r[0]=="OIR" and r[1]=="A06-09": r[6]="stays OPEN (D-44 P2); A09 records code facts only"
out=sys.argv[1]
with open(out,"w",encoding="utf-8",newline="") as f:
    w=csv.writer(f,delimiter="\t",quoting=csv.QUOTE_MINIMAL,lineterminator="\n")
    w.writerow(["group","id","title_or_owner_cell","owning_part","cited_by_other_parts","status","note"])
    w.writerows(rows)
