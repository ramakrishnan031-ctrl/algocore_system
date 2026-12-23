"""Check the hashes, commit IDs and counts named in the handover. args: HANDOVER REPO SOURCES_DIR"""
import hashlib, os, re, subprocess, sys
t = open(sys.argv[1], encoding="utf-8").read(); R, S = sys.argv[2], sys.argv[3]
g = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True)
f = 0
def ck(n, ok):
    global f; f += not ok; print("PASS" if ok else "FAIL", n)
for n, h in re.findall(r"(?m)^\d\. (\S+_AT_e4227f8\.\w+|A01_TO_A13\S+)\n   ([0-9a-f]{64})$", t):
    ck(n, hashlib.sha256(open(os.path.join(S, n), "rb").read()).hexdigest() == h)
ck("seven added files", len(re.findall(r"(?m)^   [0-9a-f]{64}$", t)) == 7)
old = re.findall(r"(?m)^\d\. (\S+(?:_AT_c694505\.\w+|2026-12-22_APPROVED\.md))$", t)
ck("seven deleted files, each in the A12 set", len(old) == 7 and all(os.path.exists("/mnt/project-files/a12/m5/sources_refresh/" + o) for o in old))
subj = g("log", "--format=%h %s", "--abbrev=8", "origin/main").stdout
for c in re.findall(r"\b(0d819dce|b3bea6fd|b5fb9a17|6a25b997|199eef5d|c6945056|30e7ccc6|42ea5a15|8ff645b0|0feddade|4aca1633|e4227f87)\b", t.split("Registers at")[0]):
    line = [l for l in subj.split("\n") if l.startswith(c)]; ck(c + " on main: " + (line[0][9:70] if line else "?"), bool(line))
reg = {"DECISION_REGISTER_2026-11-04": "Decision Register", "TOPIC_COMPLETION_REGISTER_2026-11-04": "Topic Completion Register", "AUDIT_FINDINGS_REGISTER_2026-11-06": "Audit Findings Register", "OPEN_ISSUES_REGISTER_2026-11-05": "Open Issues Register"}
for k, n in reg.items():
    b = subprocess.run(["git", "-C", R, "show", f"e4227f87:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/{k}.md"], capture_output=True, check=True).stdout
    ck(n + " hash", f"- {n} {hashlib.sha256(b).hexdigest()[:16]} (" in t)
print("longest line", max(map(len, t.split("\n"))), "; FAILS", f)
