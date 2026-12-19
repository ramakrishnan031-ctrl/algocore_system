"""C00: pin checks. Every COMMITTED_PINS.tsv line against `git show 35a0516:<path>` (SHA-256, bytes, last
commit) and every PROVENANCE_PINS.tsv line against inputs/<copied path> (SHA-256, bytes).
Output: raw/C00_pins.txt."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C00_pins.txt")
fails = 0

out.w("# C00 pin checks; REPO HEAD expected", lib.COMMIT_FULL)
head = lib.git("rev-parse", "HEAD").decode().strip()
ok = head == lib.COMMIT_FULL
fails += 0 if ok else 1
out.w("HEAD", head, "OK" if ok else "FAIL")

out.w("")
out.w("# COMMITTED_PINS.tsv: path | sha256 listed | sha256 found | bytes listed | bytes found | last commit listed"
      " | last commit found | result")
n = 0
with open(os.path.join(lib.INPUTS, "COMMITTED_PINS.tsv"), encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        path, sha, nbytes, last = line.split("\t")
        b = lib.show_bytes(path)
        s = lib.sha256(b)
        lc = lib.git("log", "-1", "--format=%h", "--abbrev=7", lib.COMMIT, "--", path).decode().strip()
        res = (s == sha and str(len(b)) == nbytes and lc == last)
        fails += 0 if res else 1
        n += 1
        out.w(path, "|", sha[:8], "|", s[:8], "|", nbytes, "|", len(b), "|", last, "|", lc, "|",
              "OK" if res else "FAIL")
out.w("committed pins checked:", n)

out.w("")
out.w("# PROVENANCE_PINS.tsv: copied path | sha256 listed | sha256 found | bytes listed | bytes found | result")
m = 0
with open(os.path.join(lib.INPUTS, "PROVENANCE_PINS.tsv"), encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        path, sha, nbytes = parts[0], parts[1], parts[2]
        p = os.path.join(lib.INPUTS, path)
        with open(p, "rb") as g:
            b = g.read()
        s = lib.sha256(b)
        res = (s == sha and str(len(b)) == nbytes)
        fails += 0 if res else 1
        m += 1
        out.w(path, "|", sha[:8], "|", s[:8], "|", nbytes, "|", len(b), "|", "OK" if res else "FAIL")
out.w("provenance pins checked:", m)
out.w("")
out.w("TOTAL FAILURES:", fails)
out.w("RESULT:", "ALL PINS MATCH" if fails == 0 else "PIN CHECK FAILED")
out.close()
print("committed", n, "provenance", m, "failures", fails)
