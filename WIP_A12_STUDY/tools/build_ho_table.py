"""Builds the 156-row owner-row table of the A12 handoff evidence from the ledger TSV and Claude's mapping.
Usage: python3 -I -B build_ho_table.py <inherited_156.tsv> <out_md_fragment>
Disposition codes: R = the cited A12 statements re-read the same mechanism on the A12 side;
A = the A12 side is examined in the AUDIT (pointer to the nearest A12 statement, or none);
C = context only: no A12 code in the 13 files carries the item's mechanism.
"""
import sys

MAP = {
    # A01
    "C11": ("EM-S001, SN-S058", "A"), "C13": ("RC-S003, EM-S065", "A"), "C14": ("EM-S012, EM-S036, RC-S003", "A"),
    "C15": ("RC-S003, EM-S065", "A"), "C16": ("RC-S003, RC-S005", "A"), "C19": ("EM-S012, EM-S036, RC-S003", "A"),
    "C23": ("EM-S045, EM-S048", "A"), "C23 (e) and (g": ("EM-S045, EM-S048", "A"), "C35": ("EM-S038", "A"),
    "C41": ("RC-S003", "A"), "B-36": ("EM-S038", "A"), "W-15": ("EM-S036, EM-S038", "R"),
    "M-11": ("RC-S043", "R"), "M-12": ("RC-S043, EM-S041", "A"), "M-16": ("RC-S050, RC-S064", "A"),
    "M-19": ("EM-S008", "A"), "M-20": ("—", "A"), "M-24": ("EM-S008, EM-S010", "R"),
    "M-28": ("RC-S015, RC-S019, RC-S050", "R"), "M-39": ("SN-S010, SN-S052", "R"),
    # A02
    "L-02": ("EM-S008, EM-S010", "R"), "L-06": ("EM-S001, EM-S008", "A"), "V-09": ("EM-S004", "R"),
    "T-05": ("—", "C"), "F-11": ("SN-S011, SN-S051", "A"), "F-14": ("SN-S002, SN-S010, SN-S040", "A"),
    "K-06": ("EM-S018, EM-S048, RC-S015", "R"), "K-07": ("EM-S061, RC-S055", "R"), "K-12": ("—", "A"),
    "K-14": ("EM-S047", "R"), "K-21": ("EM-S002, SN-S090", "R"),
    # A03
    "D-09": ("SN-S004", "A"), "D-14": ("EM-S041", "A"), "H-06": ("SN-S032", "R"), "H-07": ("SN-S056", "R"),
    "H-10": ("SN-S015, SN-S032, SN-S056", "A"), "H-13": ("SN-S016", "R"), "H-17": ("SN-S100", "A"),
    "P-01": ("EM-S041", "A"), "P-05": ("RC-S026 to RC-S028", "R"), "P-06": ("RC-S067, SN-S021, SN-S030", "A"),
    "P-08": ("RC-S064", "A"), "P-11": ("RC-S011 to RC-S020", "A"), "P-28": ("RC-S019", "A"),
    "P-39": ("RC-S044 to RC-S046", "R"), "Q-05": ("SN-S042, SN-S056", "R"), "Q-14": ("SN-S013, SN-S030", "A"),
    "Q-48": ("RC-S048", "R"), "Q-49": ("SN-S041", "R"), "Q-50": ("SN-S056, SN-S059", "R"),
    "R-02": ("RC-S045", "A"), "R-03": ("SN-S021, RC-S067", "R"), "R-05": ("EM-S056, EM-S062", "R"),
    "R-06": ("EM-S053, EM-S054", "R"), "R-07": ("RC-S045, RC-S046", "R"),
    "R-09": ("RC-S067, SN-S021, SN-S030, SN-S053", "A"), "U-01": ("—", "C"),
    "U-05": ("SN-S013, SN-S021, SN-S030", "R"), "U-06": ("SN-S022", "R"), "U-20": ("SN-S071", "R"),
    "U-21": ("SN-S071", "R"), "U-22": ("SN-S056, SN-S062", "A"), "U-23": ("SN-S015, SN-S016", "R"),
    "E-09": ("EM-S072", "R"), "J-30": ("SN-S071", "R"),
    # A04
    "CL-12": ("SN-S010, SN-S040, SN-S052", "R"), "CL-17": ("SN-S012, SN-S053", "R"), "CL-29": ("—", "C"),
    "AU-01": ("SN-S010", "A"), "OA-08": ("EM-S056, RC-S050", "A"), "OA-14": ("EM-S027, RC-S050", "A"),
    "OA-16": ("SN-S090", "R"), "OA-20": ("EM-S059, RC-S014", "R"), "RD-04": ("RC-S008", "A"),
    "RD-05": ("EM-S049, EM-S060", "A"), "RD-06": ("RC-S059", "A"), "RD-07": ("RC-S044", "R"),
    "RD-08": ("RC-S016", "R"), "RD-09": ("—", "A"), "RD-12": ("EM-S051, RC-S055", "A"),
    "RD-22": ("SN-S095", "R"), "RD-31": ("RC-S064", "R"), "CS-02": ("RC-S008", "R"),
    "CS-04": ("RC-S014, RC-S050", "R"), "CS-08": ("RC-S064", "R"), "CS-10": ("EM-S061, RC-S036", "R"),
    "CS-26": ("SN-S012, SN-S041, SN-S053", "R"), "RL-05": ("—", "C"), "RL-06": ("SN-S053", "A"),
    "MO-09": ("RC-S071", "A"), "MO-11": ("EM-S054, SN-S117", "R"), "MO-13": ("EM-S059, RC-S014", "A"),
    "MO-23": ("—", "A"), "MO-25": ("SN-S053, RC-S067", "R"), "PR-07": ("EM-S056, RC-S050", "A"),
    "PR-09": ("EM-S052, EM-S056", "R"), "PR-12": ("EM-S053", "R"), "PR-13": ("RC-S007, EM-S049, SN-S012", "R"),
    "CG-05": ("RC-S016", "A"), "CG-06": ("—", "A"), "CG-07": ("—", "A"), "CG-08": ("RC-S038, RC-S039", "A"),
    "CG-12": ("EM-S061", "A"), "CG-15": ("RC-S016", "A"),
    # A05
    "DC-09": ("—", "C"), "XC-04": ("EM-S051, EM-S061", "A"),
    # A06
    "EV-04": ("RC-S064", "A"), "EV-08": ("SN-S020", "R"), "EV-21": ("RC-S064", "R"), "XA-01": ("SN-S023", "A"),
    # A07
    "SL-25": ("—", "C"), "SR-06": ("SN-S020", "R"), "SR-20": ("EM-S073", "R"), "EG-02": ("EM-S036, EM-S041", "R"),
    "RP-17": ("EM-S073", "R"), "XS-20": ("—", "C"),
    # A08
    "FC-03": ("—", "A"), "VO-34": ("SN-S023", "R"), "RT-07": ("EM-S041", "R"), "RT-08": ("EM-S041", "A"),
    "RT-09": ("—", "A"), "RT-14": ("SN-S023", "A"), "RT-33": ("EM-S041, EM-S064", "R"),
    # A09
    "PD-02": ("EM-S061", "R"), "PD-05": ("EM-S061, RC-S036", "A"), "PD-14": ("—", "A"),
    "PD-20": ("EM-S061, RC-S055", "R"), "RE-22": ("EM-S039, EM-S041", "R"), "FL-06": ("RC-S064", "A"),
    "FL-08": ("RC-S064", "R"), "FL-09": ("RC-S019, RC-S046", "A"), "FL-10": ("EM-S039, EM-S040", "R"),
    "FL-12": ("EM-S044", "A"), "FL-13": ("RC-S063", "A"), "FL-16": ("RC-S011 to RC-S020", "A"),
    "FL-19": ("—", "A"), "FL-29": ("SN-S057", "R"), "LR-01": ("RC-S059", "R"), "LR-04": ("RC-S060", "R"),
    "LR-05": ("—", "A"), "LR-06": ("RC-S038", "A"), "LR-07": ("—", "A"), "LR-08": ("RC-S026", "A"),
    "LR-09": ("—", "A"), "LR-14": ("RC-S043, RC-S061", "R"), "LR-17": ("RC-S066", "A"),
    "LR-20": ("EM-S039", "R"), "GA-02": ("—", "A"),
    # A10
    "AE-36": ("EM-S001, EM-S004", "R"), "AS-02": ("—", "A"), "AS-07": ("RC-S064", "A"), "AS-08": ("—", "A"),
    "AL-01": ("RC-S071", "A"), "AL-02": ("RC-S045", "A"), "AL-03": ("EM-S045", "A"), "AX-01": ("RC-S064", "R"),
}

NOTES = {"LR-20": "a pointer to FL-10 (A09 AUDIT 9.3)"}
# AFR rows whose cells contain escaped pipes shift the columns; their classification is written by hand here.
ORIG_OVERRIDE = {"GA-02": "UNKNOWN / NOT ESTABLISHED; no treatment"}


def clean(text):
    """First clause of a classification or status cell, with no unbalanced bracket, at most 45 characters."""
    text = " ".join(text.split()).rstrip(".")
    if text.count("(") != text.count(")"):
        text = text.split("(")[0].strip()
    return short(text, 45)


def short(text, n):
    text = " ".join(text.split())
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(" ", 1)[0]
    return cut + " …"


def main():
    src, out = sys.argv[1], sys.argv[2]
    rows, missing = [], []
    for i, line in enumerate(open(src, encoding="utf-8"), 1):
        t, it, found, cls, st, fnd = (line.rstrip("\n").split("\t") + [""] * 6)[:6]
        if it not in MAP:
            missing.append(it)
            continue
        ptr, disp = MAP[it]
        if found == "Y":
            c = clean(cls.split(";")[0].split(". ")[0])
            s = clean(st.split(";")[0].split(". ")[0])
            orig = f"{c}; {s}" if s else c
        else:
            orig = "AUDIT row (no AFR finding)"
        orig = ORIG_OVERRIDE.get(it, orig).replace("`", "")
        title = NOTES.get(it, short(fnd, 95) if fnd else "—")
        label = it if not it.startswith("C23 (e)") else "C23 (e) and (g)"
        rows.append(f"| {i} | {t} | {label} | {orig} | {title} | {ptr} | {disp} |")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("| # | Topic | Item | Original classification; status | Finding (short) | A12 side | Disp. |\n")
        fh.write("|---|---|---|---|---|---|---|\n")
        fh.write("\n".join(rows) + "\n")
    counts = {d: sum(1 for r in rows if r.endswith(f"| {d} |")) for d in "RAC"}
    print(f"ROWS {len(rows)}; MISSING MAP {len(missing)} {missing}; R {counts['R']} A {counts['A']} C {counts['C']}")


if __name__ == "__main__":
    main()
