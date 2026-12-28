"""check.py REPO : checks the closure change in REPO's working tree against HEAD and the sources; does not use build.py."""
import subprocess, sys, re, os
R = sys.argv[1]; H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"; T = REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
git = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True, check=True).stdout
rd = lambda p: open(R + "/" + p, encoding="utf-8").read()
old, new = git("show", "HEAD:" + T).split("\n"), rd(T).split("\n"); msg = open(H + "/MESSAGE.txt", encoding="utf-8").read()
bad = n = 0
def ck(name, ok, info=""):
    global bad, n; n += 1; bad += not ok; print("PASS" if ok else "FAIL", name, "" if ok else info)
ch = [i for i, (a, b) in enumerate(zip(old, new)) if a != b]
ck("only this register changes; same number of lines; exactly 4 lines changed", git("diff", "HEAD", "--name-only").split() == [T] and len(old) == len(new) and len(ch) == 4, ch)
a = old.index("| Topic ID | A19 |"); nm = [old[i].split(" | ")[0].strip("| ") for i in ch[1:]]
ck("the three fields are A19's: Status, Publication reference, Closure date", nm == ["Status", "Publication reference", "Closure date"] and all(a < i < a + 20 for i in ch[1:]), nm)
v, st, pub, clo = (new[i] for i in ch); ent = v[len(old[ch[0]]):]; flat = msg.replace("\n", " ")
ck("revision history extended only", v.startswith(old[ch[0]]) and ent.startswith(" Hundred-and-ninety-ninth version, 2026-12-28:") and v.count("Hundred-and-ninety-ninth") == 1)
ck("the 198th version is the one before", old[ch[0]].rfind("version, 2026") == old[ch[0]].rfind("Hundred-and-ninety-eighth version") + len("Hundred-and-ninety-eighth "))
base = git("rev-parse", "HEAD").strip(); ck("full approval commit ID (= base) in Publication reference; short ID in the version entry, Status and message", base in pub and all(base[:8] in x for x in (ent, st, msg)))
o = rd(REG + "OPEN_ISSUES_REGISTER_2026-11-05.md"); sec = re.split(r"^#{2,3} ", o, flags=re.M)
mine = {s[:6]: s for s in sec if re.match(r"A19-\d\d", s)}
no = [k for k, s in mine.items() if not (re.search(r"^\| Status \| [^|]*\bOPEN\b", s, re.M) and all(re.search(r"^\| " + w + r" \| \S", s, re.M) for w in ("Question or discrepancy", "Evidence", "Impact", "Owner", "Next action")))]
ck("OIR: exactly A19-01 to A19-30, each OPEN with question, evidence, impact, owner, next action", sorted(mine) == [f"A19-{i:02d}" for i in range(1, 31)] and not no, no)
ck("OIR: exactly A19-01 to A19-09 hold a ChatGPT suggestion as input for Phase 2 consideration", sorted(k for k, s in mine.items() if re.search(r"^\| Resolution \|.*ChatGPT.*Phase 2 consideration", s, re.M)) == [f"A19-0{i}" for i in range(1, 10)], [k for k, s in mine.items() if re.search(r"^\| Resolution \|.*Phase 2 consideration", s, re.M)])
lab = [k for k, s in mine.items() if re.match(r"A19-\d\d[^\n]*L-\d", s)]
ck("OIR titles: labels L-1 to L-19 are A19-10 to A19-28; R-1 is A19-29; R-2 is A19-30", sorted(lab) == [f"A19-{i}" for i in range(10, 29)] and "R-1" in mine["A19-29"].split("\n")[0] + mine["A19-29"][:1500] and "R-2" in mine["A19-30"][:1500] and "test_instrument_cache.py" in mine["A19-30"], lab)
rec = rd([p for p in git("ls-files").split("\n") if "A19_RECONCILED" in p][0])
U = ["RU-20", "UN-20", "XS-20", "TS-20", "CV-20"]; s12 = rec[rec.index("\n## 12."):rec.index("\n## 13.")]
ck("the five UNKNOWN records are those of the record's section 12; named in Status, Closure date and message", sorted(re.findall(r"^\| ([A-Z]{2}-20)\b", s12, re.M)) == sorted(U) and all(u in x for u in U for x in (st, clo, flat)))
s8 = rec[rec.index("\n## 8."):rec.index("\n## Part B")]; r8 = re.findall(r"^\| ([A-Z]{2}-U\d{3}) \|.*\| ([^|]+) \|$", s8, re.M)
ck("the STUDY's 7 UNKNOWN items are each carried by one of the five records (record, section 8)", len(r8) == 7 and all(set(c.strip().split(", ")) <= set(U) for _, c in r8), r8)
s13 = rec[rec.index("\n## 13."):rec.index("\n## 14.")]
ck("the conflicts are IC-01 to IC-06 in the record's section 13, each with its group entry; Part D exists", re.findall(r"^\| (IC-\d\d) .*A19-0\d \|$", s13, re.M) == [f"IC-0{i}" for i in range(1, 7)] and "## Part D" in rec)
g = rec[rec.index("\n## 18."):rec.index("\n## Part D")]; ids = re.findall(r"^\| G\d[^|]*\| ([^|]*)\|", g, re.M)
tot = [x for r in ids for x in re.findall(r"\b[A-Z]{2}-\d\d\b", r)]; ck("52 findings in nine groups, all different", len(ids) == 9 and len(tot) == len(set(tot)) == 52, (len(ids), len(tot)))
d = rd(REG + "DECISION_REGISTER_2026-11-04.md"); d81 = d[d.index("## D-81"):]
ck("the figures 202, 448 and 34 and the closure terms are D-81's", all(x in d81 for x in ("202 of the 448 files were only listed", "the 34 set-aside test files (A18, D-79; D-77) were not opened, which is no finding and no statement that they have no defect", "S1 to S5")) and all(x in clo for x in ("202 of the 448 files were only listed", "34 set-aside test files (A18, D-79; D-77) were not opened, which is no finding and no statement that they have no defect")))
ck("Status keeps the account of the approval and the history word for word", old[ch[1]].split("A19 is not closed:")[0].split("on 2026-12-28 ", 1)[1] in st and
   old[ch[1]][old[ch[1]].index("UNDER REVIEW before"):-2] in st)
ck("Publication reference: everything before the changed words is unchanged", pub.startswith(old[ch[2]].split("published with the approval commit")[0]) and pub.endswith("(Document 07, section 6.3). |"))
ck("nothing out of date: no 'not closed', no 'to be verified'", not any(re.search("not closed|to be verified", x, re.I) for x in (ent, st, pub, clo)))
ck("the pushed closure commit is not called verified; S1 to S5 wait for it and for Rama's instruction", "complete only when ChatGPT has verified the pushed closure commit" in clo and all("S1 to S5" in x and "Rama's instruction" in x and re.search("(when|after) ChatGPT has verified (the|this) pushed", x) for x in (ent, st, flat)))
ck("closing resolves nothing; no treatment agreed; no Phase 2 work", all("resolves" in x for x in (ent, st, clo, msg)) and "agrees to no treatment" in clo and "authorises no Phase 2 work" in clo and "not approved" in clo)
ck("message: lines up to 78 characters, Co-Authored-By last, no session link", max(map(len, msg.split("\n"))) <= 78 and msg.rstrip().split("\n")[-1] == "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" and "session" not in msg)
ck("no template residue of A15", not re.search(r"A15|D-78|TW-04|c3feb887|thirteen|seven\b", ent + pub + clo + msg + st.split("APPROVED BY RAMA")[0]))
print(f"{n - bad} PASS, {bad} FAIL")
