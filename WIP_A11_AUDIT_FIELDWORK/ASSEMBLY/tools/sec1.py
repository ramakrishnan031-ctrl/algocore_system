"""Build AUDIT section 1 (frag/sec1.md) from the assembler's text frag/sec1_text.md by script: the one placeholder
%RES11% is replaced by RESOLUTION section 11 (its heading line and its body, up to the next '====' rule), quoted
unchanged in a fenced text block. Stops if the RESOLUTION's SHA-256 differs from its pin, if the placeholder is not found
exactly once, or if the quoted lines are not found in the RESOLUTION as one run.
Usage: python3 -I -B sec1.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

RESF = os.path.join(C.ROOT, "inputs", "assembly", "A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt")
RES_SHA = "32285c26c0882966f622b012d7fa23e6f85c510d38ba1b4e8f247c38389b17a8"
HEAD = "11. PROCESS DEVIATION LEDGER, ROUNDS 1 TO 8"


def main():
    if C.sha256_file(RESF) != RES_SHA:
        raise SystemExit("STOP: RESOLUTION SHA-256 differs from its pin")
    lines = C.read(RESF).split("\n")
    hs = [i for i, ln in enumerate(lines) if ln.startswith(HEAD)]
    if len(hs) != 1:
        raise SystemExit("STOP: RESOLUTION section 11 heading found %d times" % len(hs))
    h = hs[0]
    if not lines[h + 1].startswith("===="):
        raise SystemExit("STOP: no rule after the section 11 heading")
    end = next(i for i in range(h + 2, len(lines)) if lines[i].startswith("===="))
    body = lines[h + 2:end]
    while body and not body[-1].strip():
        body.pop()
    quoted = [lines[h]] + body
    block = "```text\n" + "\n".join(quoted) + "\n```"
    if ("\n".join(body)) not in C.read(RESF):
        raise SystemExit("STOP: quoted body not found as one run")
    src = C.read(os.path.join(C.TOOLS, "frag", "sec1_text.md"))
    if src.count("%RES11%") != 1:
        raise SystemExit("STOP: placeholder found %d times" % src.count("%RES11%"))
    out = src.replace("%RES11%", block)
    with open(os.path.join(C.TOOLS, "frag", "sec1.md"), "w", encoding="utf-8") as f:
        f.write(out)
    print("frag/sec1.md written: RESOLUTION lines %d to %d quoted (%d lines); %d characters" % (
        h + 1, h + 1 + len(body) + 1, len(quoted), len(out)))


if __name__ == "__main__":
    main()
