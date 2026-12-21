#!/usr/bin/env python3
"""V81 (part C): presence of the drafting helper's work on the temporary branch, as DWIP holds it at 3b75837b.

Own code. Read-only git in DWIP (ls-tree, cat-file -p, log), at the pinned commit only; draft/, briefs/ and
PROGRESS_LOG.md in the fieldwork folder; the hand-back in inputs/checker/. Output: check/raw/V81_branch.txt.
A. every file of draft/ against WIP_A11_FIELDWORK/STEP10/draft/ in DWIP at 3b75837b (SHA-256), and files on one side
   only; the two briefs saved there against briefs/ (for information);
B. PROGRESS_LOG.md lines 1 to 58 against DWIP's copy, line by line, and that copy's lines and SHA-256 against the
   hand-back;
C. the drafting helper's saves on the branch (git log -- WIP_A11_FIELDWORK/STEP10, at 3b75837b): each with its time
   (committer time, shown in IST) and message, against PROGRESS_LOG.md (the line that names its commit, with that
   line's time and message) and the hand-back (29 saves; 28 logged; the last logged and the final save).
No author or committer name or e-mail is read or written (the log format asks for hash, time and subject only).
"""
import datetime
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DWIP_COMMIT = "3b75837bdf5e507e2ea2b518ceb8dbdc03a3f6f5"
SUB = "WIP_A11_FIELDWORK/STEP10"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


def git(*args):
    r = subprocess.run(["git", "-C", lib.DWIP] + list(args), capture_output=True, check=True)
    return r.stdout


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tree(prefix):
    res = {}
    for rec in git("ls-tree", "-r", "-z", DWIP_COMMIT, "--", prefix).split(b"\0"):
        if not rec:
            continue
        meta, path = rec.split(b"\t", 1)
        mode, typ, obj = meta.decode().split()
        res[path.decode("utf-8")] = (mode, typ, obj)
    return res


def main():
    out("V81 PRESENCE ON THE TEMPORARY BRANCH - part C (step10-checker, own script); DWIP at %s" % DWIP_COMMIT)
    head = git("rev-parse", "HEAD").decode().strip()
    out("DWIP HEAD: %s (equal to the pinned commit: %s)" % (head, head == DWIP_COMMIT))
    out("")
    # A ----------------------------------------------------------------------------------------------------------
    T = tree(SUB + "/draft")
    dw = {p[len(SUB) + 1:]: v for p, v in T.items()}
    mine = []
    for dp, dn, fn in os.walk(lib.DRAFT):
        for f in fn:
            mine.append(os.path.relpath(os.path.join(dp, f), lib.ROOT))
    mine = sorted(mine)
    eq, diff = 0, []
    modes = sorted(set(v[0] for v in dw.values()))
    for p in mine:
        if p not in dw:
            continue
        b = git("cat-file", "-p", dw[p][2])
        with open(os.path.join(lib.ROOT, p), "rb") as f:
            m = f.read()
        if sha(b) == sha(m):
            eq += 1
        else:
            diff.append((p, sha(m)[:8], sha(b)[:8]))
    out("A draft/: %d files; DWIP %s/draft/: %d files (modes %s); equal by SHA-256: %d; differing: %s; only in "
        "draft/: %s; only in DWIP: %s" % (len(mine), SUB, len(dw), modes, eq, diff, [p for p in mine if p not in dw],
                                          [p for p in dw if p not in mine]))
    for key in ("draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md", "draft/START_LOG.md",
                "draft/DRAFTER_SELF_CHECK_2026-12-20.txt"):
        if key in dw:
            out("A-main\t%s\tDWIP blob SHA-256 %s" % (key, sha(git("cat-file", "-p", dw[key][2]))))
    TB = tree(SUB + "/briefs")
    for p, v in sorted(TB.items()):
        b = git("cat-file", "-p", v[2])
        local = os.path.join(lib.ROOT, "briefs", os.path.basename(p))
        lb = open(local, "rb").read() if os.path.exists(local) else None
        out("A-briefs\t%s\tDWIP %s\tfieldwork briefs/ %s\t%s" % (
            os.path.basename(p), sha(b)[:8], sha(lb)[:8] if lb is not None else None,
            "EQUAL" if lb is not None and sha(lb) == sha(b) else "DIFFERENT"))
    out("")
    # B ----------------------------------------------------------------------------------------------------------
    TP = tree(SUB + "/PROGRESS_LOG.md")
    pb = git("cat-file", "-p", TP[SUB + "/PROGRESS_LOG.md"][2])
    P_dw = pb.decode("utf-8").split("\n")
    if P_dw and P_dw[-1] == "":
        P_dw = P_dw[:-1]
    with open(os.path.join(lib.ROOT, "PROGRESS_LOG.md"), encoding="utf-8") as f:
        P_now = f.read().split("\n")
    with open(os.path.join(lib.ROOT, "inputs", "checker", "DRAFTER_HANDBACK_2026-12-21.txt"), encoding="utf-8") as f:
        HB = f.read().split("\n")
    hb_pl = [x for x in HB if x.startswith("- PROGRESS_LOG.md")]
    dl = [i + 1 for i in range(max(len(P_dw), 58)) if (P_dw[i] if i < len(P_dw) else None) != (
        P_now[i] if i < len(P_now) else None)]
    out("B DWIP's PROGRESS_LOG.md: %d lines, SHA-256 %s; the hand-back says: %s" % (len(P_dw), sha(pb),
                                                                                    hb_pl[0] if hb_pl else None))
    out("B PROGRESS_LOG.md now: %d lines; lines 1 to 58 equal to DWIP's copy: %s; lines differing: %s" % (
        len(P_now) - (1 if P_now[-1] == "" else 0), not [x for x in dl if x <= 58], [x for x in dl if x <= 58]))
    out("")
    # C ----------------------------------------------------------------------------------------------------------
    log = git("log", "--format=%H%x09%cI%x09%s", DWIP_COMMIT, "--", SUB).decode("utf-8").strip().split("\n")
    saves = []
    for x in log:
        h, t, s = x.split("\t", 2)
        ti = datetime.datetime.fromisoformat(t).astimezone(IST)
        m = re.match(r"^WIP A11 step 10: (.*) \(temporary branch; never merged into main\)$", s)
        saves.append((h, ti, m.group(1) if m else "(other form) " + s))
    saves.reverse()
    out("C saves on the branch touching %s, up to %s: %d" % (SUB, DWIP_COMMIT[:8], len(saves)))
    out("C n | time (IST) | commit | message | PROGRESS_LOG line naming the commit: its time and quoted message | "
        "agreement")
    n_logged = 0
    for k, (h, ti, msg) in enumerate(saves, 1):
        hits = [(i, x) for i, x in enumerate(P_now[:58], 1) if h in x]
        if hits:
            n_logged += 1
            i, x = hits[0]
            lt = x[:21]
            mq = re.search(r'backup "([^"]*)"', x)
            run_at = re.search(r"run at ([0-9]{2}[:][0-9]{2}) IST", x)
            same_msg = bool(mq) and mq.group(1) == msg
            ref = run_at.group(1) if run_at else lt[12:17]
            tdiff = (int(ref[:2]) * 60 + int(ref[3:5])) - (ti.hour * 60 + ti.minute)
            if tdiff < -720:
                tdiff += 1440
            agree = "message %s; logged time %s (%s) vs save %s: %+d min" % (
                "equal" if same_msg else "DIFFERENT (%r)" % (mq.group(1) if mq else None), ref,
                "run at" if run_at else "line time", ti.strftime("%H:%M"), tdiff)
            out("C\t%d\t%s\t%s\t%s\tline %d (%s)\t%s" % (k, ti.strftime("%d-%b %H:%M:%S"), h, msg, i, lt.strip(),
                                                       agree))
        else:
            out("C\t%d\t%s\t%s\t%s\tnot named in PROGRESS_LOG lines 1 to 58" % (k, ti.strftime("%d-%b %H:%M:%S"),
                                                                                  h, msg))
    logged_hashes = set(re.findall(r"SAVED AND VERIFIED: wip/a11-fieldwork @ ([0-9a-f]{40})", "\n".join(P_now[:58])))
    out("C saves named in PROGRESS_LOG lines 1 to 58: %d of %d; commits named there that are not saves on the branch: "
        "%s" % (n_logged, len(saves), sorted(logged_hashes - set(s[0] for s in saves))))
    hb_lines = [(i, x) for i, x in enumerate(HB, 1) if re.search(r"backups? |[0-9a-f]{40}", x)][:8]
    for i, x in hb_lines:
        out("C hand-back line %d: %s" % (i, lib.excerpt(x, 0, 200)))
    out("C the final save %s is the last on the branch: %s; time %s IST" % (
        DWIP_COMMIT[:8], saves[-1][0] == DWIP_COMMIT, saves[-1][1].strftime("%H:%M:%S")))
    h = lib.write_raw("V81_branch.txt", OUT)
    print("V81: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
