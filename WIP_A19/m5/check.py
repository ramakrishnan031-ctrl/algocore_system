"""check.py : independent checks of the record's text against the committed files and the technical records."""
import re, glob, sys
D = "/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/"; T = glob.glob(D + "TOPIC*/A19*/")[0]
rd = lambda p: open(p, encoding="utf-8").read()
s = rd(sys.argv[1]); own = "\n".join(rd(p) for p in glob.glob(T + "**/*.md", recursive=True)); aud = rd(glob.glob(T + "A19_AUDIT_2*")[0]); stu = rd(glob.glob(T + "A19_STUDY*")[0])
bad = []
def ck(n, c, w=""):
    print("PASS" if c else "FAIL", n, w); bad.append(n) if not c else None
ids = lambda t: set(re.findall(r"\b(?:RN|SC|IT|UT|FI|PI|CR)-[SU]\d{3}\b|\bCR-[TC]\d\d\b|\b(?:TF|PI|IS)-\d{3}\b|\b(?:RU|GU|EE|UN|XT|XS|TS|CV|IC)-\d\d\b|\bA19-P\d{3}\b|\bM-\d\d\b", t))
plain = re.sub(r"\bA(?!19)\d\d [A-Z]{1,2}-?\d+", "", s)
ck("own IDs exist in the committed topic files", not ids(plain) - ids(own), ids(plain) - ids(own))
miss = []
for a, i in set(re.findall(r"\b(A(?!19)\d\d) ([A-Z]{1,2}-?\d{2}(?:-\d\d)?)\b", s)):
    t = "\n".join(rd(p) for p in glob.glob(D + f"TOPIC*/{a}_*/**/*.md", recursive=True))
    if not re.search(r"\b" + re.escape(i) + r"\b", t): miss.append((a, i))
ck("IDs of other topics exist in their files", not miss, miss)
R7 = {"01": rd(glob.glob(D + "00*/01_*")[0]).split("\n"), "02": rd(glob.glob(D + "00*/02_*")[0]).split("\n")}
idx = [p for p in glob.glob(D + "00*/*") if "INDEX" in p.upper()]; print("index file:", [p.split("/")[-1] for p in idx]); R7["Index"] = rd(idx[0]).split("\n")
sec = s[s.index("## 7. "):s.index("## 8. ")]; miss = []; nq = 0
for l in sec.split("\n"):
    if not (m := re.match(r"\| ((?:0[12]|Index) L\d+[^|]*) \| (.*?) \|", l)): continue
    src = ""; f = None
    for x, a in re.findall(r"(?:(0[12]|Index) )?L(\d+)", m[1]): f = x or f; src += "\n".join(R7[f][int(a) - 1:int(a) + 2]) + "\n"
    for q in re.findall(r'"([^"]+)"', m[2]) + re.findall(r"\b\d{3}\b", re.sub(r'"[^"]*"', "", m[2])):
        nq += 1
        if q.replace("`", "") not in src.replace("`", "").replace("**", ""): miss.append((m[1][:30], q))
ck(f"section 7: {nq} quotes and figures stand at the named lines (within 2 lines)", not miss, miss)
hs = lambda t: set(re.findall(r"(?m)^#{2,3} (\d+(?:\.\d+)?)", t))
grab = lambda w: {x for m in re.findall(r"\b" + w + r" ((?:\d+(?:\.\d+)?(?:, )?)+)", s) for x in re.findall(r"\d+(?:\.\d+)?", m)}
ck("AUDIT sections exist", not grab("AUDIT") - hs(aud), grab("AUDIT") - hs(aud)); ck("STUDY sections exist", not grab("STUDY") - hs(stu), grab("STUDY") - hs(stu))
refs = {x for m in re.findall(r"(?<!\w )\bsections? ((?:\d+(?:\.\d+)?(?:, | and | to )?)+)", s) for x in re.findall(r"\d+(?:\.\d+)?", m)}; print("section refs not own (documents, ledger):", sorted(refs - hs(s)))
prev, tb, n8 = None, [], 0
for n, l in enumerate(s.split("\n"), 1):
    if l.startswith("|"):
        c = len(re.split(r"(?<!\\)\|", l)); tb.append((n, c)) if prev is not None and c != prev else None; prev = c if prev is None else prev; n8 += 1
    else: prev = None
ck(f"tables are regular ({n8} rows)", not tb, tb[:5])
reg = "".join(rd(p) for p in glob.glob("/home/user/algocore_system/doc/00*/04*/*.md")); W = lambda t: " ".join(t.split())
for q in ["Do not carry any group or finding forward as an agreed treatment at this stage.", "For all questions: 'OPEN' & For future system: ChatGPT suggestion is accepted (meaning add your suitable suggestion for each questions)", "Read again at xhigh", "Confirmed"]:
    ck("Rama's words in the registers and in the record: " + q[:40], q in W(reg) and q in s)
i12 = aud.index("## 12."); s12 = aud[i12:aud.index("## 13.")]; b = s[s.index("**Findings that belong together**"):s.index("**The 40 MATCH")]
fam = [re.findall(r"\b[A-Z]{2}-\d\d\b", x) for x in re.findall(r"\(([^()]*\b[A-Z]{2}-\d\d[^()]*)\)", b)]
sf = [set(re.findall(r"\b(?:RU|GU|EE|UN|XT|XS|TS|CV)-\d\d\b", l)) for l in s12.split("\n") if re.search(r"\b[A-Z]{2}-\d\d\b", l)]
ck("the six families as in AUDIT 12", len(fam) == 6 and all(any(set(x) == y for y in sf) for x in fam), [sorted(set(x) ^ min(sf, key=lambda y: len(y ^ set(x)))) for x in fam])
ck("no trailing blanks, no {marks}, no session link, no pronoun he/his", not re.search(r"[ \t]+$|\{[A-Z_0-9]+\}|claude\.ai|\b[Hh]e\b|\b[Hh]is\b", s, re.M), re.findall(r".{20}\b[Hh](?:e|is)\b.{20}", s)[:5])
print("BAD", bad)
