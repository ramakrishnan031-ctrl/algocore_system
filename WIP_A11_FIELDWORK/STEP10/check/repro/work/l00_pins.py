#!/usr/bin/env python3
"""A11 step 10, drafting helper: pin checks (prompt item 2).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l00_pins.py
Inputs: REPO at commit 10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1 (git rev-parse, git show, git log);
        inputs/COMMITTED_PINS.tsv, inputs/PROVENANCE_PINS.tsv and the files under inputs/provenance/;
        tools/ and briefs/ files (SHA-256 only).
Output: draft/raw/L00_pins.txt (no timestamps; deterministic).
Checks: (a) REPO HEAD; (b) the four tool and brief files; (c) the two pin files; (d) every line of
COMMITTED_PINS.tsv (SHA-256 and bytes of `git show 10a51ac:<path>`, last commit by `git log -1`) and of
PROVENANCE_PINS.tsv (SHA-256 and bytes of inputs/<copied path>).
"""
import hashlib
import os
import subprocess
import sys

REPO = "/home/user/a11_step10_ro/algocore_system"
COMMIT = "10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1"
F = "/home/user/a11_step10_fieldwork"
OUT = os.path.join(F, "check", "repro", "raw", "L00_pins.txt")

EXPECTED_FILES = [
    ("bed2bcf48167834e9288b6adc92ebbe4cf5858abe07a1e624e59b5ca64a40d21", F + "/tools/backup_wip_step10.sh"),
    ("67acaae52a5dedaa91516bb10cbc1a8815671b05d115bb22262d97afb95b96d5", F + "/tools/scan_identifiers.py"),
    ("0330b369ba0ca54c54fb2d98bdc92e81dac780fb8d7bea0de67e67bca2c55cdc", F + "/briefs/BRIEF_STEP10_COMMON.md"),
    ("5d9a4570f14a2f0ca7af087a1e6fa1dbd7daebbe4feb70cdc02d7eff5862b5f4", F + "/briefs/BRIEF_STEP10_DRAFTER.md"),
    ("18617babd50782e3daa58a9e227073c7ba741fcd3f046aa686e7ff7222e92c5d", F + "/inputs/COMMITTED_PINS.tsv"),
    ("faf3db4f1d2beb151eeed6883a2a0926735b52121eaeb2091ead20ed074db944", F + "/inputs/PROVENANCE_PINS.tsv"),
]


def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args), check=True, capture_output=True).stdout


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest(), len(data)


def read_file(path):
    with open(path, "rb") as fh:
        return fh.read()


def tsv_rows(path):
    rows = []
    for line in read_file(path).decode("utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        rows.append(line.split("\t"))
    return rows


def main():
    out = []
    fails = 0
    total = 0
    out.append("L00 pin checks; commit %s" % COMMIT)
    out.append("")
    out.append("(a) REPO HEAD")
    head = git("rev-parse", "HEAD").decode().strip()
    total += 1
    ok = head == COMMIT
    fails += 0 if ok else 1
    out.append("%s HEAD expected=%s actual=%s" % ("OK" if ok else "FAIL", COMMIT, head))
    out.append("")
    out.append("(b)+(c) tools, briefs and pin files")
    for exp, path in EXPECTED_FILES:
        total += 1
        act, n = sha_bytes(read_file(path))
        ok = act == exp
        fails += 0 if ok else 1
        out.append("%s %s expected=%s actual=%s bytes=%d" % ("OK" if ok else "FAIL", path, exp, act, n))
    out.append("")
    out.append("(d1) inputs/COMMITTED_PINS.tsv: sha256 and bytes of git show %s:<path>; last commit by git log -1"
               % COMMIT[:7])
    crow = tsv_rows(F + "/inputs/COMMITTED_PINS.tsv")
    for r in crow:
        path, exp_sha, exp_bytes, exp_last = r[0], r[1], int(r[2]), r[3]
        total += 1
        act, n = sha_bytes(git("show", "%s:%s" % (COMMIT, path)))
        last = git("log", "-1", "--format=%H", COMMIT, "--", path).decode().strip()
        ok = act == exp_sha and n == exp_bytes and last.startswith(exp_last)
        fails += 0 if ok else 1
        out.append("%s %s sha256 exp=%s act=%s bytes exp=%d act=%d last exp=%s act=%s" % (
            "OK" if ok else "FAIL", path, exp_sha, act, exp_bytes, n, exp_last, last[:8]))
    out.append("")
    out.append("(d2) inputs/PROVENANCE_PINS.tsv: sha256 and bytes of inputs/<copied path>")
    prow = tsv_rows(F + "/inputs/PROVENANCE_PINS.tsv")
    for r in prow:
        path, exp_sha, exp_bytes = r[0], r[1], int(r[2])
        total += 1
        act, n = sha_bytes(read_file(os.path.join(F, "inputs", path)))
        ok = act == exp_sha and n == exp_bytes
        fails += 0 if ok else 1
        out.append("%s inputs/%s sha256 exp=%s act=%s bytes exp=%d act=%d" % (
            "OK" if ok else "FAIL", path, exp_sha, act, exp_bytes, n))
    out.append("")
    out.append("COMMITTED_PINS rows: %d; PROVENANCE_PINS rows: %d" % (len(crow), len(prow)))
    out.append("RESULT: %d checks, %d OK, %d FAIL" % (total, total - fails, fails))
    out.append("ALL PINS MATCH" if fails == 0 else "PIN CHECK FAILED")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out[-3:]))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
