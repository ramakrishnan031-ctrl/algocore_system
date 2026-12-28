"""request.py HH:MM "<chatgpt verification text>" : the review request for the closure diff."""
import sys, re, subprocess, hashlib, difflib, textwrap
t, ver = sys.argv[1:3]; v = dict(l.strip().split("=") for l in open("vars.sh")); D = "A19_CLOSURE_EXACT_DIFF_2026-12-28.txt"
raw = open(D, encoding="utf-8").read(); L = raw.split("\n"); m = [l for l in L if l.startswith("-") and not l.startswith("---")]; p = [l for l in L if l.startswith("+") and not l.startswith("+++")]
assert len(m) == len(p) == 4
at = [int(x) for x in re.findall(r"^@@ -(\d+)", raw, re.M)]; names = ["Revision history", "Status", "Publication reference", "Closure date"]
w = lambda s: "\n".join(textwrap.wrap(s, 126, initial_indent="    ", subsequent_indent="    ", break_long_words=False, break_on_hyphens=False))
out = []
for n, a, b in zip(names, m, p):
    if b[1:].startswith(a[1:]): out += ["  added at the end:", w(b[len(a):].strip()), ""]; out.insert(len(out) - 3, f"{n}:"); continue
    x, y = re.split(r"(?<= )", a[1:]), re.split(r"(?<= )", b[1:]); out.append(f"{n}:")
    ops = [list(o) for o in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes()]
    # join changes that are separated by fewer than 12 unchanged words
    g = []
    for o in ops:
        if o[0] == "equal" and (o[2] - o[1] >= 12 or not g or o is ops[-1]): g.append(o)
        elif g and g[-1][0] != "equal": g[-1] = ["replace", g[-1][1], o[2], g[-1][3], o[4]]
        else: g.append(["replace"] + o[1:])
    chk = "".join("".join(x[o[1]:o[2]]) if o[0] == "equal" else "".join(y[o[3]:o[4]]) for o in g); assert chk == b[1:]
    for o in g:
        if o[0] == "equal": continue
        r, q = "".join(x[o[1]:o[2]]).strip(), "".join(y[o[3]:o[4]]).strip()
        if r: out += ["  removed:", w(r), "  in its place:", w(q)]
        else: out += [f"  added after \"...{''.join(x[max(0, o[1]-8):o[1]]).strip()}\":", w(q)]
    out.append("")
msg = open("MESSAGE.txt", encoding="utf-8").read(); chk = open("check.txt").read(); assert " 0 FAIL" in chk
assert "RESULT: PASS (0 failed)" in open("validator.txt").read() and "FINDINGS 0" in open("scan.txt").read() and open("rehearsal.txt").read().count("RESULT: PASS") == 2
reg = hashlib.sha256(open("built/TOPIC_COMPLETION_REGISTER_2026-11-04.md", "rb").read()).hexdigest(); assert hashlib.sha256(open(D, "rb").read()).hexdigest() == v["DSHA"]
s = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 CLOSURE COMMIT: REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW
Date: 28-Dec-2026, {t} IST. From: Claude (Opus 5.6), for ChatGPT (through Rama).
Basis: {ver}
Nothing of this change is committed. It is committed only after your PASS and Rama's separate approval.
READING NOTE: this file has @C@ characters in @N@ lines; its last line is "END". The diff has {len(raw):,} characters in {raw.count(chr(10))} lines, four of
them very long; your view may cut them. Section 3 gives every removed and added word; the rest of the four lines is unchanged.

1. FILES (two)
This request, and {D}
  SHA-256 {v['DSHA']}
  from main {v['BASE']}; 1 file, 4 lines changed: the Topic Completion Register, 199th version
  Tree after the commit: {v['TREE']}
  Register after the change: SHA-256 {reg}

2. WHAT THE WHOLE DIFF CHANGES (A19's entry and the revision history only)
- Status: CLOSED on 2026-12-28, with A19-01 to A19-30, the five UNKNOWN records and the six conflicts still open and carried forward. The
  closure is complete when you have verified the pushed closure commit; S1 to S5 may start only after that, on Rama's instruction.
- Publication reference: the approved record at commit f4fe966e. Closure date: 2026-12-28, with everything that stays open named.
Not changed: every other topic and file; every finding, treatment, label, answer and count. The record's section 23 stays as approved: it
gives the position at the approval, and this register holds the topic's status, as for A15.

3. THE EXACT WORDS (by program from the diff; line breaks only for reading)
{chr(10).join(out).rstrip()}

4. CHECKS ON THE EXACT TREE
- Project validator: 95 checks, PASS. Identifier scan: 0 findings. Commit, push and post-push checks rehearsed on a throwaway copy: PASS.
- Claude's own check of the change against the committed record and registers: {chk.strip().split(chr(10))[-1]}.

5. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {hashlib.sha256(msg.encode()).hexdigest()})
-------------------------------------------------------------------------------
{msg.rstrip()}
-------------------------------------------------------------------------------
"Reviewed by ChatGPT (PASS); Rama's go-ahead given" becomes true only with both; without them no commit is made.

6. CLOSURE CONDITIONS (Document 05, section 11.2; Document 04, section 11)
- Every issue was raised with Rama, whose confirmed answer to each is OPEN; Rama agreed to the closure with them (D-81, P2).
- A19-01 to A19-30 are OPEN in the Open Issues Register with question, evidence, impact, owner and next action, are listed in A19's field
  "Open issues" (unchanged here) and stand in the record's section 19.
- Coverage is complete in the scope that Rama approved (D-80); the 202 listed and 34 set-aside test files are named, not hidden.

7. ANSWER ASKED FOR
PASS or NOT PASS for the diff and the message, with every required and minor point in one reply. After your PASS and Rama's approval, Claude
commits exactly this diff, pushes, checks it from a fresh clone and asks for PUSH VERIFIED. Then your Sources are refreshed.

8. SOURCES
No change at this step.

END
"""
s = s.replace("@N@", str(s.count("\n"))); q = next(z for k in range(len(s) - 9, len(s) + 9) for z in [s.replace("@C@", f"{k:,}")] if len(z) == k)
open("A19_CLOSURE_REVIEW_REQUEST_2026-12-28.txt", "w", encoding="utf-8").write(q); print(len(q), max(map(len, q.split("\n"))))
