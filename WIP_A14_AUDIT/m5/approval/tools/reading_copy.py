"""Reading copy of the approval change: for each changed line the words removed and the words added; new parts in full."""
# reading_copy.py CFG BUILT OUT
import difflib, os, runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); B = sys.argv[2].rstrip("/") + "/"; BASE = C["BASE"]
o = ["# READING COPY OF THE A14 APPROVAL CHANGE (not a repository file)", "",
     f"The words removed and added, line by line. The RECONCILED TOPIC RECORD is compared with the version ChatGPT passed ({C['DRAFT_SHA'][:8]}); "
     "in the exact diff it is a new file. The exact diff governs.", ""]
order = ["RECONCILED", "A14_STUDY", "A14_AUDIT_2026", "INTENT", "SEND_PATH", "CRITICAL_FILES", "CRON_ALERTS", "CALL_SITES", "STORED_TRACES", "SOURCE_FILE", "HANDOFFS", "DECISION", "AUDIT_FIND", "OPEN_ISS", "TOPIC_COMP"]
P = [os.path.relpath(os.path.join(d, f), B) for d, _, fs in os.walk(B) for f in fs]
P.sort(key=lambda p: next(i for i, k in enumerate(order) if k in os.path.basename(p))); assert len(P) == 15
for p in P:
    f = os.path.basename(p); new = open(B + p, encoding="utf-8").read().split("\n")
    old = (open(C["DRAFT"], encoding="utf-8").read() if "RECONCILED" in f else subprocess.run(["git", "-C", C["REPO"], "show", BASE + ":" + p], capture_output=True, check=True).stdout.decode()).split("\n")
    o += ["---", "", f"## {f}", ""]
    for t, a, b, c, e in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if t == "equal": continue
        if b - a != e - c:
            if a != b:
                o += [f"**Line {c+1}: {b-a} line replaced by {e-c} lines. Removed:**", ""] + old[a:b] + ["", "**In its place:**", ""] + new[c:e] + [""]; continue
            o += [f"**Line {c+1}: {e-c} lines added:**", ""] + new[c:e] + [""]; continue
        for x, y, n in zip(old[a:b], new[c:e], range(c + 1, e + 1)):
            sm = difflib.SequenceMatcher(None, x.split(" "), y.split(" "), autojunk=False); X, Y = x.split(" "), y.split(" ")
            ops = [q for q in sm.get_opcodes() if q[0] != "equal"]; m = []
            for q in ops:                                   # join changes that stand close together
                if m and q[1] - m[-1][1] <= 6 and q[3] - m[-1][3] <= 6: m[-1][1], m[-1][3] = q[2], q[4]
                else: m.append([q[1], q[2], q[3], q[4]])
            lab = {3: "Status", 5: "Revision history"}.get(n) or (x.split(" | ")[0].strip("| ") if x.startswith("| ") else x[:60].strip("*- ") + " …")
            o += [f"**Line {n} ({lab})**", ""]
            for i, j, k, l in m:
                cut = " ".join(X[max(0, i-8):i])
                r, z = " ".join(X[i:j]), " ".join(Y[k:l])
                o += [f"- after \"{'… ' if i > 8 else ''}{cut}\": " + (f"REMOVED \"{r}\"" if r else "") + ("; " if r and z else "") + (f"ADDED \"{z}\"" if z else "")]
            o += [""]
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(o) + "\n"); print(len(o), sum(map(len, o)))
