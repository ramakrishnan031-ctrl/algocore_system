"""Builds two tables of the A12 handoff evidence: the AUDIT records whose Owner text names A12 with no owner-row
handoff (from owner_text_a12.tsv, rows with covered = N) and the Open Issues Register entries that name A12 (from
oir_a12.tsv), each with Claude's A12-side pointer and disposition.
Usage: python3 -I -B build_ho_tables_2.py <owner_text_a12.tsv> <oir_a12.tsv> <out_owner_md> <out_oir_md>
Disposition codes as in build_ho_table.py: R re-read by the cited A12 statements; A examined in the AUDIT; C context.
"""
import re
import sys

OT = {
    ("A01", "(no ID)"): ("section 12: the MIS and EOD pollers; what the second reconcile can change",
                         "EM-S013, EM-S038, RC-S003, RC-S006", "R"),
    ("A02", "L-18"): ("the consumers of the MIS values", "EM-S001, EM-S008, EM-S009", "R"),
    ("A02", "K-15"): ("a caller of the notifier", "EM-S032, EM-S033, SN-S033, SN-S051", "A"),
    ("A02", "K-32"): ("a script owner", "SN-S010, SN-S040, SN-S052", "A"),
    ("A03", "H-04"): ("the end-of-day clean-up", "SN-S022, SN-S023", "A"),
    ("A03", "H-09"): ("the transitions", "RC-S013, RC-S038", "A"),
    ("A03", "H-11"): ("a reader and writer of time stamps", "SN-S013, SN-S024", "A"),
    ("A03", "P-03"): ("CHECK1 and the backfill script", "RC-S017, SN-S070", "R"),
    ("A03", "P-04"): ("CHECK1", "RC-S018", "R"),
    ("A03", "P-09"): ("a consumer of the ENTRY join", "RC-S015, RC-S019", "A"),
    ("A03", "P-10"): ("the CHECK1 log text", "RC-S013", "A"),
    ("A03", "Q-03"): ("recovery (event types)", "EM-S064", "A"),
    ("A03", "Q-09"): ("the order reconciliation status (CHECK9)", "RC-S047, RC-S048", "A"),
    ("A03", "Q-22"): ("the reconciliation readers", "SN-S056, SN-S059", "A"),
    ("A03", "R-01"): ("its raw writers", "RC-S013, RC-S038, EM-S062, SN-S021", "A"),
    ("A03", "R-12"): ("owner (EOD `_human_order_symbols_for_date`)", "EM-S063", "A"),
    ("A03", "U-04"): ("owner of the script", "SN-S021", "R"),
    ("A03", "U-07"): ("owner of the script", "SN-S024", "R"),
    ("A03", "U-08"): ("the prune rule", "SN-S023", "R"),
    ("A03", "U-09"): ("owner", "SN-S023", "A"),
    ("A03", "U-10"): ("owner", "SN-S023", "R"),
    ("A03", "U-17"): ("a script owner", "SN-S004", "A"),
    ("A03", "U-18"): ("a script owner", "SN-S004", "A"),
    ("A03", "G-12"): ("the W8 receipt", "SN-S071", "R"),
    ("A03", "G-23"): ("a writer of dated file names", "SN-S071", "A"),
    ("A03", "G-29"): ("a script family with no clean-up", "SN-S071", "A"),
    ("A04", "AU-05"): ("a script owner; none of the eight scripts is A12's", "SN-S010", "C"),
    ("A04", "RD-35"): ("CHECK 6", "RC-S044", "R"),
    ("A04", "CS-03"): ("its exception handlers", "RC-S005, RC-S008, RC-S010, EM-S017", "A"),
    ("A04", "MO-24"): ("its set of final statuses", "RC-S014, RC-S067", "R"),
    ("A04", "PR-05"): ("the reconciler's use", "RC-S015", "R"),
    ("A04", "PR-08"): ("the reconciler's exit rows", "RC-S036, RC-S050", "A"),
    ("A04", "PR-14"): ("a caller of the CO cancel", "EM-S053, EM-S054", "A"),
    ("A07", "EG-05"): ("the unwired clear (EG-02)", "EM-S036, EM-S041", "R"),
    ("A08", "RT-21"): ("point (8): the EOD fire and parked candidates (runtime)", "EM-S041", "A"),
    ("A09", "PD-04"): ("a caller of the helpers", "RC-S055", "A"),
    ("A09", "RE-11"): ("routes that leave PENDING and UNKNOWN_IN_FLIGHT trades", "RC-S044, RC-S064", "A"),
    ("A09", "(no ID)"): ("section 8.1: A12 code read at the interface; the recovery wiring", "RC-S064", "C"),
    ("A09", "LR-02"): ("G3's zero guard", "RC-S059", "A"),
    ("A09", "LR-15"): ("the reconciler's publishers", "RC-S043", "R"),
    ("A11", "RQ-04"): ("the stuck-EXITING reader", "RC-S026 to RC-S028", "R"),
    ("A11", "RQ-50"): ("stuck-EXITING recovery and CHECK1", "RC-S011, RC-S026", "A"),
    ("A11", "XF-38"): ("runtime facts on its side", "—", "A"),
    ("A11", "GT-06"): ("the reconciler's thread and lock", "RC-S005, RC-S070", "A"),
    ("A11", "GT-14"): ("CHECK1's exit-price resolution", "RC-S016", "R"),
    ("A11", "GT-17"): ("closure classification, the contract's writer", "RC-S017, RC-S024, INV-S022", "A"),
    ("A11", "GT-23"): ("the prepass's call site", "RC-S006", "R"),
    ("A11", "GT-25"): ("the callers' handling", "RC-S006, RC-S008", "A"),
    ("A11", "SH-05"): ("the reconciler named in a text; no innings code", "—", "C"),
    ("A11", "LC-02"): ("G5b and the reconciler", "RC-S052 to RC-S056, RC-S070", "A"),
    ("A11", "LC-03"): ("the reconciler's orphan handling", "RC-S030 to RC-S034", "A"),
    ("A11", "LC-06"): ("its workers at shutdown", "—", "A"),
    ("A11", "LC-08"): ("ORC's comment on relayed CRITICAL lines", "—", "A"),
}

OIR_OWNER = {
    "A01-13": ("EM-S007, EM-S045, EM-S048", "A"), "A01-18": ("EM-S007, EM-S038", "A"), "A01-19": ("RC-S003", "A"),
    "A02-11": ("RC-S055", "A"), "A03-06": ("RC-S018", "A"), "A03-10": ("SN-S004", "A"), "A03-12": ("—", "C"),
    "A03-16": ("SN-S022, SN-S023", "A"), "A03-17": ("SN-S014, SN-S032, SN-S042, SN-S056", "A"),
    "A03-20": ("SN-S016", "R"), "A03-21": ("EM-S041, EM-S064", "A"), "A03-22": ("EM-S041", "A"),
    "A03-28": ("RC-S017", "A"), "A03-29": ("RC-S017", "A"), "A03-30": ("RC-S045, EM-S062", "A"),
    "A03-31": ("SN-S021, RC-S067", "A"), "A03-34": ("RC-S014, RC-S067, SN-S021, SN-S030", "A"),
    "A03-35": ("RC-S064", "A"), "A03-36": ("—", "C"), "A03-37": ("SN-S056", "A"), "A03-39": ("SN-S042, SN-S056", "A"),
    "A03-40": ("SN-S032", "R"), "A03-44": ("EM-S041", "A"), "A03-46": ("SN-S071", "A"),
    "A04-16": ("RC-S050, RC-S064", "A"), "A04-17": ("EM-S027, EM-S056, SN-S090, SN-S091", "A"),
    "A04-19": ("RC-S044, SN-S053", "A"), "A04-20": ("EM-S049, RC-S059", "A"), "A04-25": ("EM-S024, RC-S014", "A"),
    "A04-28": ("SN-S012, SN-S041, SN-S053", "A"), "A04-34": ("RC-S018", "A"), "A04-36": ("RC-S038", "A"),
    "A04-37": ("RC-S015", "A"), "A05-07": ("—", "C"),
}

OIR_MENTION = {
    "A01-14": "SN-S113", "A09-11": "RC-S066 (label only)", "A10-02": "EM-S001, EM-S004, SN-S080",
    "A10-24": "—", "A10-27": "RC-S064", "A10-34": "EM-S045", "A11-02": "RC-S066", "A11-03": "RC-S071",
    "A11-19": "RC-S052", "A11-31": "RC-S028", "A11-53": "RC-S026 to RC-S028", "A11-54": "RC-S070",
    "A11-56": "RC-S052, RC-S064", "A11-58": "—", "A11-59": "RC-S065", "A11-60": "RC-S038, RC-S053",
    "A11-61": "—", "A11-64": "RC-S071", "A11-68": "INV-S022",
}


def clean(text, n):
    t = text.split(" — ", 1)[-1].strip().replace("|", "/")
    if len(t) > n:
        t = t[:n].rsplit(" ", 1)[0] + " …"
    if t.count("`") % 2:
        t = t.replace("`", "")
    return t


def status_short(s):
    s = s.replace("|", "/")
    hist = ""
    for tag in ("OPEN FOR RAMA", "OPEN QUESTION", "not asked", "OPEN"):
        if tag in s.split("Treatment:")[0]:
            hist = tag
            break
    out = f"history {hist}" if hist else ""
    if "KNOWN DEFECT reading" in s[:40]:
        out = f"KNOWN DEFECT reading {hist}"
    m = re.search(r"Treatment: ([A-Za-z ]+?)(?: \(|;|\.|$)", s)
    if m:
        out += f"; treatment {m.group(1).strip()}"
    return out or clean(s, 40)


def item_short(title):
    return clean(title.split(":")[0].split(" (STUDY")[0], 40)


def question_short(q):
    q = re.sub(r"^(History[^:]*|Question|Batch [^:]*|Part [^:]*):\s*", "", q.replace("|", "/"))
    return clean(q, 80)


def main():
    ot_tsv, oir_tsv, out_ot, out_oir = sys.argv[1:5]
    rows, missing = [], []
    for line in open(ot_tsv, encoding="utf-8"):
        f = line.rstrip("\n").split("\t")
        if f[2] != "N":
            continue
        key = (f[0], f[1])
        if key not in OT:
            missing.append(key)
            continue
        named, ptr, disp = OT[key]
        rows.append(f"| {len(rows) + 1} | {f[0]} | {f[1]} | {clean(f[3], 70)} | {named} | {ptr} | {disp} |")
    with open(out_ot, "w", encoding="utf-8") as o:
        o.write("| # | Topic | Record | Heading (short) | A12 named for | A12 side | Disp. |\n")
        o.write("|---|---|---|---|---|---|---|\n")
        o.write("\n".join(rows) + "\n")
    cnt = {"R": 0, "A": 0, "C": 0}
    for r in rows:
        cnt[r.rsplit("|", 2)[1].strip()] += 1
    print(f"OWNER-TEXT ROWS {len(rows)}; MISSING MAP {len(missing)} {missing}; R {cnt['R']} A {cnt['A']} C {cnt['C']}")

    own, men, miss2 = [], [], []
    for line in open(oir_tsv, encoding="utf-8"):
        f = line.rstrip("\n").split("\t")
        if f[0] == "OWNER":
            if f[1] not in OIR_OWNER:
                miss2.append(f[1])
                continue
            ptr, disp = OIR_OWNER[f[1]]
            own.append(f"| {len(own) + 1} | {f[1]} | {item_short(f[2])} | {question_short(f[3])} | {status_short(f[4])} | {ptr} | {disp} |")
        else:
            if f[1] not in OIR_MENTION:
                miss2.append(f[1])
                continue
            men.append(f"| {len(men) + 1} | {f[1]} | {clean(f[2], 60)} | {status_short(f[4])} | {OIR_MENTION[f[1]]} |")
    with open(out_oir, "w", encoding="utf-8") as o:
        o.write("| # | Entry | AUDIT item | Question (short) | Status | A12 side | Disp. |\n|---|---|---|---|---|---|---|\n")
        o.write("\n".join(own) + "\n\n")
        o.write("Entries that name A12 outside the Owner field (context only):\n\n")
        o.write("| # | Entry | Title (short) | Status | Nearest A12 statement |\n|---|---|---|---|---|\n")
        o.write("\n".join(men) + "\n")
    c2 = {"R": 0, "A": 0, "C": 0}
    for r in own:
        c2[r.rsplit("|", 2)[1].strip()] += 1
    print(f"OIR OWNER ROWS {len(own)}; MENTION ROWS {len(men)}; MISSING MAP {len(miss2)} {miss2}; "
          f"R {c2['R']} A {c2['A']} C {c2['C']}")


if __name__ == "__main__":
    main()
