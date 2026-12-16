"""Test the short names of AUDIT 1.7 against the drafts: for each short name, the drafts that define it with the same
path, or with another path, and the drafts that use it without a definition.
Usage: python3 -I -B h_short.py
"""
import re

F = "/home/user/a11_audit_fieldwork"
DRAFTS = {
    "AU1": "AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md",
    "AU2": "AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md",
    "AU3": "AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md",
    "AU4": "AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md",
    "AU5": "AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md",
    "AU6": "AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md",
    "AU7": "AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md",
}
A = open(F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md", encoding="utf-8").read().split("\n")


def main():
    s = next(i for i, l in enumerate(A) if l.startswith("- Short names (as the parts use them)"))
    line = A[s]
    pairs = re.findall(r"\b([A-Z]{2,3}) ([a-z_]+/[a-z_]+\.(?:py|sql|yaml))", line)
    print("short names in 1.7:", len(pairs))
    texts = {k: open(F + "/" + v, encoding="utf-8").read() for k, v in DRAFTS.items()}
    for sn, path in pairs:
        same, other, used = [], [], []
        base = path.split("/")[-1]
        for k, t in texts.items():
            # a definition: the short name and a path within 60 characters on one line, in either order
            defs = re.findall(r"(?:\b%s\b[ =:(`]{1,4}`?([\w/]+\.(?:py|sql|yaml)))|(?:`?([\w/]+\.(?:py|sql|yaml))`? ?[(=]\s?`?%s\b)" % (sn, sn), t)
            paths = set(a or b for a, b in defs)
            if any(p.endswith(base) for p in paths):
                same.append(k)
            elif paths:
                other.append("%s:%s" % (k, ",".join(sorted(paths))[:80]))
            elif re.search(r"\b%s L\d" % sn, t):
                used.append(k)
        print("%-4s %-34s same:%s other:%s used-without-definition:%s" % (sn, path, ",".join(same) or "-", ";".join(other) or "-", ",".join(used) or "-"))


if __name__ == "__main__":
    main()
