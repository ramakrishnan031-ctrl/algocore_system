"""Word-level view of what changed: for each changed line, the removed and added pieces."""
import difflib, os, re, subprocess, sys
B = "/home/user/a12_work/m5/approval/built/"
R = "/home/user/algocore_system/"
BASE = "6a25b99744e2df001f29653a8c1c884e29cb6efe"
for d, _, fs in sorted(os.walk(B)):
    for f in sorted(fs):
        p = os.path.relpath(os.path.join(d, f), B)
        new = open(B + p, encoding="utf-8").read().split("\n")
        if "RECONCILED" in f:
            old = open("/mnt/project-files/a12/m5/package/" + f, encoding="utf-8").read().split("\n")
        else:
            old = subprocess.run(["git", "-C", R, "show", BASE + ":" + p], capture_output=True, check=True).stdout.decode().split("\n")
        print("\n=====", f)
        for t, a, b, c, e in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if t == "equal":
                continue
            if b - a == e - c:
                for x, y, n in zip(old[a:b], new[c:e], range(c + 1, e + 1)):
                    X, Y = re.findall(r"\s+|\S+", x), re.findall(r"\s+|\S+", y)
                    i = 0
                    while i < min(len(X), len(Y)) and X[i] == Y[i]: i += 1
                    j = 0
                    while j < min(len(X), len(Y)) - i and X[-1 - j] == Y[-1 - j]: j += 1
                    print(f"L{n} -[{''.join(X[i:len(X)-j])[:1500]}]\n     +[{''.join(Y[i:len(Y)-j])[:4200]}]")
            else:
                print(f"L{c+1}: {b-a} lines out, {e-c} lines in")
                for y in new[c:e]:
                    print("   +", y[:200])
