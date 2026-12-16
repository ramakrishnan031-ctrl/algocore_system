"""Section I scans over the AUDIT and the intent-sources file, printing each hit with its line, its AUDIT section and a
short context, for reading: (A) "approved"/"approval"; (B) V2 design, repair, recommendation wording; (C) absolute
machine paths; (D) brief, prompt, log and working-notes names; (E) wording that would change another topic's record.
Usage: python3 -I -B i_scan2.py <A|B|C|D|E> [maxctx]
"""
import re, sys

F = "/home/user/a11_audit_fieldwork/ASSEMBLY/"
FILES = ["A11_AUDIT_2026-12-16.md", "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"]
PAT = {
    "A": r"\bapprov\w*",
    "B": r"\bV2\b|\brecommend\w*|\bshould\b|\bought to\b|\bmust be (?:changed|fixed|replaced|added)|\brepair\w*|"
         r"\bwe propose|\bproposes?\b|\bto be fixed\b|\bfix it\b|\bremediat\w*|\brequirement\w*",
    "C": r"/home/|/root\b|/mnt/|/tmp/|/Users/|[A-Za-z]:\\\\|/opt/|/var/|/srv/|~/|/etc/|/usr/|/dev/shm",
    "D": r"BRIEF_\w*|\bbriefs?\b|\bprompts?\b|START_LOG|PROGRESS_LOG|WORKING_NOTES|\bworking[- ]notes\b|"
         r"\bstart log\b|\bprogress log\b|\blogs?/\S+|_ALLOCATION\.txt|tools/\w+\.(?:py|sh)",
    "E": r"\breclassif\w*|\b(?:is|are|was|were) (?:now )?(?:closed|answered|reclassified|changed|withdrawn)\b|"
         r"\bclos(?:es|ing) (?:A\d\d|the (?:A\d\d|entry|record))|\banswers (?:A\d\d|OIR)|\bsupersed\w+ (?:A\d\d|the A\d\d)",
    "F": r"ASSEMBLY/|AU[1-7]_CHECK/|\bAU[1-7]/|\btools/|\binputs/|\bbriefs/",
    "G": r"\bin production\b|\bin live trading\b|\bon the live machine\b",
}


def main():
    key = sys.argv[1]
    mx = int(sys.argv[2]) if len(sys.argv) > 2 else 160
    rx = re.compile(PAT[key], re.I if key not in ("C",) else 0)
    for f in FILES:
        lines = open(F + f, encoding="utf-8").read().split("\n")
        sec = ""
        n = 0
        for i, l in enumerate(lines):
            m = re.match(r"^(#{2,4}) (\d+(?:\.\d+)*)", l)
            if m:
                sec = m.group(2)
            for mm in rx.finditer(l):
                n += 1
                a = max(0, mm.start() - mx // 2)
                print("%s L%d [%s] %s: ...%s..." % (f.split("/")[-1][:24], i + 1, sec, mm.group(0),
                                                     l[a:mm.end() + mx // 2].replace("\t", " ")))
        print("== %s: %d hits for %s" % (f, n, key))


if __name__ == "__main__":
    main()
