import subprocess, difflib, hashlib, re, sys, os, shutil
C = "/home/user/a19appr/"; S = "/home/user/a19appr/scratch"; O = C + "review/"; os.makedirs(O, exist_ok=True); HM = sys.argv[1]
V = dict(l.split("=") for l in open(C + "vars.sh").read().split()); g = lambda *a: subprocess.run(["git", "-C", S, *a], check=True, capture_output=True).stdout.decode()
sha = lambda b: hashlib.sha256(b).hexdigest(); rb = lambda p: open(p, "rb").read()
names = g("diff", "--cached", "--name-only", "HEAD").split(); name = lambda n: n.split("/")[-1]
order = [n for n in names if "RECONCILED" in n] + [n for n in names if "DECISION" in n] + [n for n in names if "TOPIC_COMP" in n] + [n for n in names if "REGISTERS/" in n and ("AUDIT_FIND" in n or "OPEN_ISS" in n)] + [n for n in names if name(n)[:9] in ("A19_STUDY", "A19_AUDIT") and "evidence" not in n] + [n for n in names if "/evidence/" in n]
assert len(order) == 15
def words(x, y):
    X, Y = x.split(" "), y.split(" "); out = []
    for t, a, b, c, d in difflib.SequenceMatcher(None, X, Y, autojunk=False).get_opcodes():
        if t == "equal": continue
        ctx = " ".join(X[max(0, a - 8):a])
        out.append(f"- after \"… {ctx}\": " + "; ".join(([f"REMOVED \"{' '.join(X[a:b])}\""] if b > a else []) + ([f"ADDED \"{' '.join(Y[c:d])}\""] if d > c else [])))
    return out
def longline(x, y):     # very long lines: common prefix and suffix first
    if y.startswith(x): return [f"- at the end: ADDED \"{y[len(x):].strip()}\""]
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]: i += 1
    i = x.rfind(" ", 0, i) + 1; i = max(0, x.rfind(" ", 0, max(0, i - 60)) + 1)
    return words(x[i:], y[i:])
out = ["# READING COPY OF THE A19 APPROVAL CHANGE (not a repository file)", "", "The words removed and added, line by line. The record is compared with the version that ChatGPT passed (Revision 1, 5b2a2f7f); in the exact diff it is a new file. The exact diff governs.", ""]
base = rb("/home/user/a19m5/package_rev1/A19_RECONCILED_TOPIC_RECORD_2026-12-28_REV1.md").decode(); first = None
for n in order:
    new = open(f"{S}/{n}", encoding="utf-8").read().split("\n"); old = (base if "RECONCILED" in n else g("show", f"HEAD:{n}")).split("\n")
    out += [f"## {name(n)}", ""]
    if "/evidence/" in n and first is None: first = n
    for t, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if t == "equal": continue
        if b - a == d - c:
            for i in range(b - a):
                x, y = old[a + i], new[c + i]
                if x.startswith("| `") and x.count("|") == 4: 
                    out += [f"Line {c+i+1} (section 24): one more cell: {y[len(x):].strip(' |')}"]; continue
                out += [f"**Line {c+i+1}** ({x[:50].strip('| *')}…)", ""] + longline(x, y) + [""]
        else: out += [f"**Line {a+1}:** " + (f"{b-a} line(s) replaced by {d-c}" if b > a else f"{d-c} line(s) added after it") + ":", ""] + ["REMOVED: " + l for l in old[a:b]] + new[c:d] + [""]
    out.append("")
N = "A19_APPROVAL_READING_COPY_2026-12-28.md"; open(O + N, "w").write("\n".join(out + ["END OF THE READING COPY", ""]))
D = "A19_APPROVAL_COMMIT_EXACT_DIFF_2026-12-28.txt"; shutil.copy(C + D, O + D); assert sha(rb(O + D)) == V["DSHA"]
dim = lambda p: (lambda t: f"{len(t):,} characters, {t.count(chr(10)):,} lines; last line begins: \"{t.rstrip(chr(10)).split(chr(10))[-1][:55]}\"")(rb(p).decode())
rec = [n for n in names if "RECONCILED" in n][0]; msg = rb(C + "MESSAGE.txt")
assert "BAD 0" in open(C + "check.txt").read() and "PASS (0 failed)" in open(C + "validator.txt").read() and open(C + "rehearsal.txt").read().count("RESULT: PASS") == 2
req = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 APPROVAL COMMIT (D-81) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW
Date: 28-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your PASS of the A19 topic package, Revision 1, of today, and Rama's choice on a decision card (28-Dec-2026, 16:49 IST):
"Approve, P1 (a) and P2 (a)". Nothing is committed or pushed; main stands at {V['BASE']}.

1. FILES (three with this one; SHA-256)
{sha(rb(O + N))}  {N}
    {dim(O + N)}
    the words removed and added in all 15 files, D-81 in full; please read this one first
{V['DSHA']}  {D}
    {dim(O + D)}
    the complete exact diff: 14 files modified, 1 added. It governs. Its long part is the record that you passed, as a new file.
Your first view of a long text file can stop at about 12,000 characters. Please read to the last line given above.
Git tree after the commit: {V['TREE']}
The record as it will be committed: {sha(rb(f'{S}/{rec}'))}
The hashes of the STUDY, the AUDIT and the ten evidence files, before and after, are in the record's section 24. The registers after:
""" + "".join(f"{sha(rb(f'{S}/{n}'))}  {name(n)}\n" for n in names if "REGISTERS" in n) + f"""
2. WHAT CHANGES
- The record you passed: status APPROVED; the decisions on P1 and P2 in section 22.1 and where they bear (header, 1.1, 6, 16, 23);
  section 24 with the hashes of the files as approved.
- The STUDY, the AUDIT and eight evidence files: the status line, and one addition to the revision history. Content unchanged.
- The other two evidence files, the manifest and the inventory program, carry no DRAFT mark. They are approved with the package and are
  NOT changed; the record's section 24 says so.
- Decision Register: D-81. Audit Findings Register and Open Issues Register: the A19 source line; in the first also the entries line
  ("proposed" becomes approved, as the register's record of the AUDIT). No row and no entry changes.
- Topic Completion Register: A19 APPROVED BY RAMA, not closed.
Unchanged: every finding, label, owner, count and status. T3 stays OPEN for all 52 findings, the 19 labels stay provisional, A19-01 to
A19-30 stay OPEN, five records stay UNKNOWN / NOT ESTABLISHED, six conflicts stay unresolved, the 34 set-aside files stay unopened. D-81
says that the approval accepts no finding or interpretation, agrees to no treatment and authorises no Phase 2 work.

3. CHECKS ON THE EXACT TREE
- Validator: 95 checks, PASS. Identifier scan of the 15 files: 0 findings. Claude's own check of the change: no failure (only the named
  lines differ; both hashes of every topic file recomputed; no table row changed in the two registers; no outdated status sentence).
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS.

4. COMMIT MESSAGE (verbatim; SHA-256 {sha(msg)})
-------------------------------------------------------------------------------------------
{msg.decode()}-------------------------------------------------------------------------------------------

5. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and message, with every REQUIRED and MINOR point in one reply. After PASS and Rama's approval on a
card, Claude commits exactly this diff, pushes it and sends the post-push report for your PUSH VERIFIED. The separate closure change
(Topic Completion Register only) comes after that. No change to ChatGPT's Sources now.
END
"""
Q = "A19_APPROVAL_COMMIT_REVIEW_REQUEST_2026-12-28.txt"; open(O + Q, "w").write(req); print(dim(O + N)); print(len(req))
