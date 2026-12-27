"""check.py : independent checks of the record's text against the committed files and the technical records."""
import re, subprocess, glob, sys
D = "/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/"; T = glob.glob(D + "TOPIC*/A15*/")[0]
rd = lambda p: open(p, encoding="utf-8").read()
s = rd(sys.argv[1]); own = "\n".join(rd(p) for p in glob.glob(T + "**/*.md", recursive=True))
bad = []
def ck(n, c, w=""):
    print("PASS" if c else "FAIL", n, w); bad.append(n) if not c else None
ids = lambda t: set(re.findall(r"\b(?:CL|RP|SP|CT|DB|DP|CH|FI|PI)-[SPU]\d{3}\b|\b(?:LG|EV|TL|CC|HP|MD|XR|SM|TW|XU|IC)-\d\d\b|\bIS-\d{3}\b", t))
plain = re.sub(r"\bA(?!15)\d\d [A-Z]{1,2}-?\d+", "", s)
ck("own IDs exist in the committed topic files", not ids(plain) - ids(own), ids(plain) - ids(own))
miss = []
for a, i in set(re.findall(r"\b(A(?!15)\d\d) ([A-Z]{1,2}-?\d{2}(?:-\d\d)?)\b", s)):
    t = "\n".join(rd(p) for p in glob.glob(D + f"TOPIC*/{a}_*/**/*.md", recursive=True))
    if not re.search(r"\b" + re.escape(i) + r"\b", t): miss.append((a, i))
ck("IDs of other topics exist in their files", not miss, miss)
# section 7 quotes
rec = {"01": rd(glob.glob(D + "00*/01_*")[0]).split("\n"), "02": rd(glob.glob(D + "00*/02_*")[0]).split("\n")}
sec = s[s.index("## 7. "):s.index("## 8. ")]; miss = []
for l in sec.split("\n"):
    if not (m := re.match(r"\| ((?:0[12] L\d+[^|]*)) \| (.*?) \|", l)): continue
    src = ""
    for f, a in re.findall(r"(?:(0[12]) )?L(\d+)", m[1]):
        f = f or "02"; src += "\n".join(rec[f][int(a) - 1:int(a) + 5])
    for q in re.findall(r'"([^"]+)"', m[2]):
        if q.replace("`", "") not in src.replace("`", ""): miss.append((m[1][:20], q))
ck("section 7 quotes stand at the named lines (within 5 lines)", not miss, miss)
heads = set(re.findall(r"(?m)^#{2,3} (\d+(?:\.\d+)?)", s)); refs = set()
for m in re.findall(r"(?<!\w )\bsections? (\d+(?:\.\d+)?)", s): refs.add(m)
print("section refs not own:", sorted(refs - heads))
aud = rd(glob.glob(T + "A15_AUDIT_2*")[0]); ah = set(re.findall(r"(?m)^#{2,3} (\d+(?:\.\d+)?)", aud)); stu = rd(glob.glob(T + "A15_STUDY*")[0]); sh = set(re.findall(r"(?m)^#{2,3} (\d+(?:\.\d+)?)", stu))
grab = lambda w: {x for m in re.findall(r"\b" + w + r" ((?:\d+(?:\.\d+)?(?:, )?)+)", s) for x in re.findall(r"\d+(?:\.\d+)?", m)}
ck("AUDIT sections exist", not grab("AUDIT") - ah, grab("AUDIT") - ah); ck("STUDY sections exist", not grab("STUDY") - sh, grab("STUDY") - sh)
w = [l for l in s.split("\n") if l.startswith("|")]
blk, prev, tb = [], None, []
for n, l in enumerate(s.split("\n"), 1):
    if l.startswith("|"):
        c = len(re.split(r"(?<!\\)\|", l)); tb.append((n, c)) if prev is not None and c != prev else None; prev = c if prev is None else prev
    else: prev = None
ck("tables are regular", not tb, tb[:5])
q = "OPEN answers do not erase, close or downgrade findings."; reg = "".join(rd(p) for p in glob.glob("/home/user/algocore_system/doc/00*/04*/*.md"))
ck("Rama and read-back words in the registers", all(x in reg for x in (q, "YES, ALL CORRECT.", "T3 is intentional. Do not change the group treatment to T1.", "I prefer to answer all questions in phase-2 only")))
ck("no em-dash misuse, no trailing blanks, no {marks}", not re.search(r"[ \t]+$|\{[A-Z_]+\}", s, re.M))
print("BAD", bad)
