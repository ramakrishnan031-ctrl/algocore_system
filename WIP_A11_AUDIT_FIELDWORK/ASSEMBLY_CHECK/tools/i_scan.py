"""Section I scans over the AUDIT and the intent-sources file: (1) lines naming P7-S129, P7-S130 or P7-S132 that use
"answer", "close", "resolve" or "owner" without a negation or "OPEN FOR RAMA" nearby, for reading; (2) lines with
"KNOWN DEFECT (provisional)" outside "Draft wording: «...»", for reading.
Usage: python3 -I -B i_scan.py
"""
import re

F = "/home/user/a11_audit_fieldwork/ASSEMBLY/"
FILES = ["A11_AUDIT_2026-12-16.md", "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"]
NEG = re.compile(r"not answered|nothing (?:here |is )?answer|answers nothing|not (?:be )?answer|unanswered|stays? OPEN|stay OPEN|"
                 r"not decided|no answer|without answer|nothing is answered|none is answered|not relabel|is not answered|not closed|"
                 r"not (?:choose|name) an owner|no owner topic|open for", re.I)


def main():
    for f in FILES:
        lines = open(F + f, encoding="utf-8").read().split("\n")
        n1 = n2 = 0
        for i, l in enumerate(lines):
            if re.search(r"P7-S1(?:29|30|32)", l):
                for m in re.finditer(r"P7-S1(?:29|30|32)", l):
                    win = l[max(0, m.start() - 200):m.end() + 300]
                    if re.search(r"\banswer|\bclose[sd]? (?:it|them|the question)|\bresolve[sd]?\b|owner topic", win, re.I) and not NEG.search(win) and "OPEN FOR RAMA" not in win:
                        n1 += 1
                        print("%s L%d OPEN-ITEM WORDING: ...%s..." % (f, i + 1, win[:420]))
                        break
            t = re.sub(r"Draft wording: «.*?»", "", l)
            if "KNOWN DEFECT (provisional)" in t:
                n2 += 1
                k = t.index("KNOWN DEFECT (provisional)")
                print("%s L%d KD-PROVISIONAL: ...%s..." % (f, i + 1, t[max(0, k - 160):k + 120]))
        print(f, "open-item lines to read:", n1, "| KNOWN DEFECT (provisional) lines outside draft wording:", n2)


if __name__ == "__main__":
    main()
