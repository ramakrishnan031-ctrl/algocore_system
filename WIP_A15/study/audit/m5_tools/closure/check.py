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
a = old.index("| Topic ID | A15 |"); nm = [old[i].split(" | ")[0].strip("| ") for i in ch[1:]]
ck("the three fields are A15's: Status, Publication reference, Closure date", nm == ["Status", "Publication reference", "Closure date"] and all(i > a for i in ch[1:]), nm)
v, st, pub, clo = (new[i] for i in ch); ent = v[len(old[ch[0]]):]
ck("revision history extended only", v.startswith(old[ch[0]]) and ent.startswith(" Hundred-and-ninety-second version, 2026-12-27:") and v.count("Hundred-and-ninety-second") == 1)
ck("the 191st version is the one before", old[ch[0]].rfind("version, 2026") == old[ch[0]].rfind("Hundred-and-ninety-first version") + len("Hundred-and-ninety-first "))
base = git("rev-parse", "HEAD").strip(); ck("full approval commit ID (= base) in Publication reference; short ID in the version entry, Status and message", base in pub and all(base[:8] in x for x in (ent, st, msg)))
o = rd(REG + "OPEN_ISSUES_REGISTER_2026-11-05.md"); sec = re.split(r"^#{2,3} ", o, flags=re.M)
mine = {s[:6]: s for s in sec if re.match(r"A15-\d\d", s)}
ck("OIR: exactly A15-01 to A15-13, each OPEN with question, evidence, impact, owner, next action", sorted(mine) == [f"A15-{i:02d}" for i in range(1, 14)] and
   all(re.search(r"^\| Status \| (Label: |Reading: |Treatment: )?OPEN QUESTION", s, re.M) and all(re.search(r"^\| " + w + r" \| \S", s, re.M) for w in ("Question or discrepancy", "Evidence", "Impact", "Owner", "Next action")) for s in mine.values()), sorted(mine))
ck("OIR: each of the 13 holds a ChatGPT recommendation as input for Phase 2 consideration", len(mine) == 13 and all("Phase 2 consideration" in s and "ChatGPT" in s for s in mine.values()), [k for k, s in mine.items() if "Phase 2 consideration" not in s])
rec = rd([p for p in git("ls-files").split("\n") if "A15_RECONCILED" in p][0])
U = ["LG-10", "EV-10", "TL-10", "CC-10", "HP-10", "TW-10", "XU-10"]; s12 = rec[rec.index("\n## 12."):rec.index("\n## 13.")]
ck("the seven UNKNOWN records are those of the record's section 12; named in Status, Closure date and message", sorted(set(re.findall(r"^\| \**([A-Z]{2}-10)\b", s12, re.M))) == sorted(U) and all(u in x for u in U for x in (st, clo, msg.replace("\n", " "))), re.findall(r"^\| ([^|]+)", s12, re.M))
s13 = rec[rec.index("\n## 13."):rec.index("\n## 14.")]
ck("the conflicts are IC-01 to IC-06 in the record's section 13; Part D exists", re.findall(r"^\| (IC-\d\d)", s13, re.M) == [f"IC-0{i}" for i in range(1, 7)] and "## Part D" in rec)
g = rec[rec.index("\n## 18."):rec.index("\n## Part D")]; ids = re.findall(r"^\| G\d[^|]*\| ([^|]*)\|", g, re.M)
tot = [x for r in ids for x in re.findall(r"\b[A-Z]{2}-\d\d\b", r)]; ck("35 findings in seven groups, all different", len(ids) == 7 and len(tot) == len(set(tot)) == 35, (len(ids), len(tot)))
study = rd([p for p in git("ls-files").split("\n") if p.endswith("A15_STUDY_2026-12-27.md")][0])
ck("numbers in the record or the register: 13 UNKNOWN items of the STUDY, 202 files set aside", "13 UNKNOWN / NOT ESTABLISHED items" in "\n".join(new) and "202" in rec)
ck("Status keeps the account of the approval and the history word for word", old[ch[1]].split("A15 is not closed:")[0].split("on 2026-12-27 ", 1)[1] in st and
   old[ch[1]][old[ch[1]].index("UNDER REVIEW before"):-2] in st)
ck("Publication reference: everything before the changed words is unchanged", pub.startswith(old[ch[2]].split("published with the approval commit")[0]))
ck("nothing out of date: no 'not closed', no 'to be verified'", not any(re.search("not closed|to be verified", x, re.I) for x in (ent, st, pub, clo)))
ck("the pushed closure commit is not called verified; A18 waits for it and for Rama's instruction, in Status, version entry and message; the first also in Closure date", "complete only when ChatGPT has verified the pushed closure commit" in clo and all("A18" in x and "Rama's instruction" in x and re.search("(when|after) ChatGPT has verified (the|this) pushed", x) for x in (ent, st, msg.replace("\n", " "))))
ck("closing resolves nothing; no treatment agreed; D-77 limit stated", all("resolves" in x for x in (ent, st, clo, msg)) and "agrees to no treatment" in clo and "D-77" in clo)
ck("message: lines up to 78 characters, Co-Authored-By last, no session link", max(map(len, msg.split("\n"))) <= 78 and msg.rstrip().split("\n")[-1].startswith("Co-Authored-By: Claude Opus 5.6") and "session" not in msg)
ck("no template residue of A14", not re.search(r"A14|D-75|DV-10|3b49c3f4", ent + pub + clo + msg + st.split("APPROVED BY RAMA")[0]))
print(f"{n - bad} PASS, {bad} FAIL")
