#!/usr/bin/env python3
"""Merge one A11 part draft with its check's section-A verdicts (BRIEF_ASSEMBLY rules 2-3).

Usage: python3 -I -B merge_part.py <P1..P7> [extra changed IDs, comma separated]
Reads only the part's draft and check; writes only the part's evidence file in ASSEMBLY/evidence/.
- drops the draft's title and header block (up to the first "## " heading) and its working STATUS lines
  (keeps any substantive text a STATUS line carries, without the status words);
- after every statement block "- Pn-Snnn ..." adds "  Check (Pn CHECK A): <VERDICT> — <note verbatim>";
- for a CORRECTED verdict (or an ID in the extra list) adds a marker line before the Check line and the draft
  text as a quoted "Draft wording:" block after it; the statement text itself is then edited by hand.
The header ("<<HEADER>>") and section 0 ("<<CONVENTIONS>>") are written by hand afterwards.
"""
import os
import re
import sys

F = "/home/user/a11_fieldwork"
E = F + "/ASSEMBLY/evidence"
PARTS = {
    "P1": ("A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md", "A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md",
           "handoff receipt and first protection"),
    "P2": ("A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md",
           "A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md", "protection failure, retries and emergency exit"),
    "P3": ("A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md", "A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md",
           "smart target, breakeven and stop-loss breach"),
    "P4": ("A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md",
           "A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md",
           "structure exits, exit-leg events, exit fills and position close"),
    "P5": ("A11_P5_CNC_GTT_PROTECTION_DRAFT.md", "A11_CNC_GTT_PROTECTION_2026-12-12.md", "CNC GTT protection"),
    "P6": ("A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md", "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md",
           "slippage and shadow records"),
    "P7": ("A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md", "A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
           "lifecycle, concurrency, restart and boundary map (cross-part synthesis)"),
}
PURE_STATUS = re.compile(r"^STATUS: DONE(?: \((?:[0-9.]+ (?:to|and) [0-9.]+|P\d-S\d{3} to P\d-S\d{3})\))?\s*$")
DATED_STATUS = re.compile(r"^STATUS: DONE \(11-Dec-2026\)\.\s*")
NOTE_STATUS = re.compile(r"^STATUS: DONE \((.+)\)\s*$")


def read_verdicts(part, check_path):
    v = {}
    for ln in open(check_path, encoding="utf-8").read().splitlines():
        m = re.match(r"^\| (%s-S\d{3}) \| " % part, ln)
        if not m:
            continue
        inner = ln.strip()
        assert inner.startswith("| ") and inner.endswith(" |"), ln[:80]
        sid, verdict, note = inner[2:-2].split(" | ", 2)
        assert sid not in v, "duplicate verdict " + sid
        v[sid] = (verdict.strip(), note.strip())
    return v


def main():
    part = sys.argv[1]
    extra = set(x for x in (sys.argv[2].split(",") if len(sys.argv) > 2 else []) if x)
    draft_name, out_name, _title = PARTS[part]
    draft = os.path.join(F, part, draft_name)
    check = os.path.join(F, part, "A11_%s_CHECK.md" % part)
    verdicts = read_verdicts(part, check)
    lines = open(draft, encoding="utf-8").read().splitlines()
    first = next(i for i, ln in enumerate(lines) if ln.startswith("## "))
    body = lines[first:]
    out = ["<<HEADER>>", "", "## 0. Conventions", "", "<<CONVENTIONS>>", ""]
    seen = []
    i = 0
    n = len(body)
    sid_re = re.compile(r"^- (%s-S\d{3})\b" % part)
    while i < n:
        ln = body[i]
        if ln.startswith("STATUS:"):
            if PURE_STATUS.match(ln):
                i += 1
                # drop one blank line that followed a pure status line only if a blank line already precedes
                continue
            m = DATED_STATUS.match(ln)
            if m:
                out.append(ln[m.end():])
                i += 1
                continue
            m = NOTE_STATUS.match(ln)
            if m:
                out.append("(" + m.group(1) + ".)")
                i += 1
                continue
            raise SystemExit("unhandled STATUS line: " + ln)
        m = sid_re.match(ln)
        if not m:
            out.append(ln)
            i += 1
            continue
        sid = m.group(1)
        block = [ln]
        j = i + 1
        while j < n:
            nxt = body[j]
            if nxt.startswith(" "):
                block.append(nxt)
                j += 1
                continue
            if nxt.strip() == "":
                k = j
                while k < n and body[k].strip() == "":
                    k += 1
                if k < n and body[k].startswith(" "):
                    block.extend(body[j:k])
                    j = k
                    continue
            break
        seen.append(sid)
        if sid not in verdicts:
            raise SystemExit("no verdict for " + sid)
        verdict, note = verdicts[sid]
        changed = verdict.startswith("CORRECTED") or sid in extra
        out.extend(block)
        if changed:
            if verdict.startswith("CORRECTED"):
                out.append("  (corrected at check: %s CHECK A, %s)" % (part, sid))
            if sid in extra:
                out.append("  (corrected at E4: TODO)")
        out.append("  Check (%s CHECK A): %s — %s" % (part, verdict, note))
        if changed:
            out.append("  Draft wording:")
            for b in block:
                out.append("  > " + b.strip() if b.strip() else "  >")
        i = j
    # checks
    dup = sorted(set(s for s in seen if seen.count(s) > 1))
    missing = sorted(set(verdicts) - set(seen))
    if dup or missing:
        raise SystemExit("dup %s missing %s" % (dup, missing))
    path = os.path.join(E, out_name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out).rstrip("\n") + "\n")
    nc = sum(1 for s in seen if verdicts[s][0].startswith("CORRECTED"))
    print("%s: %d statements carried; %d CORRECTED; extra %s; written %s" % (part, len(seen), nc, sorted(extra), path))


if __name__ == "__main__":
    main()
