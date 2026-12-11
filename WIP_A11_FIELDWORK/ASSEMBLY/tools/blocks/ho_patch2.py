p = "/home/user/a11_fieldwork/ASSEMBLY/tools/build_ho.py"
s = open(p, encoding="utf-8").read()
s = s.replace('''    corr_cited = [s for s in ids if s in CORR]''', '''    corr_cited = []
    for s_ in ids:
        if s_ in CORR and s_ not in corr_cited:
            corr_cited.append(s_)''')
# general verdict quotes and final assembly
s = s.replace('''with open(OUT, "w", encoding="utf-8") as f:''', '''conv = []
for p in FILES:
    a, b, lines = CHK_GENERAL[p]
    conv.append("- %s CHECK section C (%s, L%d-L%d), its text other than the table rows:" % (
        p, CHECKS[p].replace(BASE + "/", ""), a, a + len(lines) - 1))
    conv.append("")
    for x in lines[1:]:
        if x.startswith("|") or not x.strip():
            continue
        conv.append("  > " + x.rstrip())
    conv.append("")
with open(BASE + "/ASSEMBLY/tools/blocks/ho_conv_h.md", "w", encoding="utf-8") as f:
    f.write("\\n".join(conv) + "\\n")
with open(OUT, "w", encoding="utf-8") as f:''')
s = s.replace('''nochk = [l for l in out if "NO CHECK ROW FOUND" in l]''', '''nochk = [l for l in out if "NO CHECK ROW FOUND" in l]
import os
HEAD = BASE + "/ASSEMBLY/tools/blocks/ho_head.md"
if os.path.exists(HEAD) and "--write" in sys.argv:
    head = open(HEAD, encoding="utf-8").read()
    convh = open(BASE + "/ASSEMBLY/tools/blocks/ho_conv_h.md", encoding="utf-8").read()
    body = open(OUT, encoding="utf-8").read()
    doc = head.replace("@@CONV_H@@\\n", convh) + "\\n" + body
    with open(EV + "A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md", "w", encoding="utf-8") as f:
        f.write(doc)
    print("WROTE EV-HO", doc.count("\\n"), "lines")''')
open(p, "w", encoding="utf-8").write(s)
print("ok")
