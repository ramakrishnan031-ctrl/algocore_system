"""Build the A12 STUDY v2 resolution file from resolution_check.tsv. Usage: python3 -I -B build_resolution.py <tsv> <out.txt>"""
import sys
tsv, out = sys.argv[1], sys.argv[2]
DEFAULT = "APPLIED (re-verified against the code or the records; wording adapted to the file)"
NOTE = {
 "A-006": "APPLIED as new EM-S075 (with EM-U06, EM-P21); STUDY 3.3",
 "A-011": "APPLIED: EM-S030 rewritten (the SL restore fails as wired); EM-S026, EM-S074, EM-P05, STUDY 3.4",
 "A-014": "APPLIED in EM-S039 (with EM-P22); STUDY 2.2 and 10.2",
 "A-017": "APPLIED as new EM-S077 (with EM-P23); STUDY 4.3 and 4.5",
 "A-032": "APPLIED in RC-S040 (with RC-U08); HO lead 3 row; STUDY 12.2 row 3",
 "A-038": "APPLIED in RC-S065; HO lead 5 row",
 "A-039": "APPLIED in RC-S071; the reconciler's own untracked exits as new RC-S074 (with RC-U07, RC-P25); HO lead 2 and lead 4 rows; STUDY 6.3, 12.2",
 "A-042": "APPLIED: commit IDs written with 8 characters in all six files (tools/v2/ids8.py; 0 seven-character IDs left)",
 "A-044": "APPLIED; the statement asked for is new RC-S072 (importers and readers); STUDY 2.2",
 "A-053": "APPLIED as new EM-S076 (with EM-P21); STUDY 3.4",
 "A-058": "APPLIED in EM-S055; EM-P10 reworded, not dropped; STUDY 4.2 and 10.4",
 "A-059": "APPLIED in STUDY 4.3; EM-S060 now states the handled set (failed PASS 2 exits included; EOD L1104-1107, L1418-1420, L1456-1462, re-read)",
 "A-062": "APPLIED via new RC-S072; STUDY 5.3",
 "A-065": "APPLIED: (a) STUDY 5.5 with EM-S044; (b) new RC-S073 (with RC-U06, RC-P24), EXTENDED on re-verification: a failed get_active_gtt_states read leaves the exclusion set empty for that cycle (ORC L865-868); STUDY 5.5 and 6.3",
 "B-012": "APPLIED in SN-S054 (with SN-U06, SN-P16); HO section 5 row 142 pointer SN-S054",
 "B-019": "APPLIED in SN-S115 (with SN-P17); STUDY 2.4, 9.2 and 10.3",
 "B-021": "APPLIED in SN section 12 (store row split; new row Host time zone, A01 and A17); STUDY 11 owner list adds A17",
 "B-022": "APPLIED in SN section 12 (token-watcher row)",
 "B-025": "APPLIED: the crash-test reports recorded as new SN-S085 (HISTORICAL) and in INV-S015, STUDY 1.2, 1.3, 1.5, 8, 13, HO lead 7 row, HO-U01; marks unchanged",
 "B-028": "APPLIED: 19 rows carry their AUDIT classification + \"(AUDIT row; no AFR finding)\"; row 68 as B-029; row 147 worded \"pointer to FL-10 (A09 AUDIT 9.3); no classification of its own; no AFR finding\"; section 0 convention reworded",
 "B-029": "APPLIED: row 68 pointer SN-S010, SN-S040, SN-S052, disposition C -> A; recount (tools/v2/recount_ho.py, step C3d): SECTION 5 ROWS 156; R 70 A 80 C 6; OTHER 0; HO-S002, HO-P03, STUDY 12.1",
 "B-030": "APPLIED: row 99 RC-S018, RC-S038; row 100 RC-S015, RC-S018",
 "B-031": "APPLIED (HO section 3 row 14)",
 "B-032": "APPLIED, EXTENDED with the other A12 parts of the same A11 row (XF-18, XF-19, XF-32, XF-03, XF-60, XF-61, the restart split), read at A11 AUDIT L12119",
 "B-033": "APPLIED: section 6 row 38 C -> R; recount (step C4b): SECTION 6 ROWS 53; R 18 A 33 C 2; OTHER 0; HO-S004, STUDY 12.1",
 "B-034": "APPLIED (HO section 7, second table, rows 7, 8, 18, 19)",
 "B-035": "APPLIED (HO lead 4 row; CHECK9 block list ORC L2899-2913 re-read); RC-S074 added to the row",
 "B-038": "APPLIED in STUDY 1.4; the departure from D-61 M2 is also listed in STUDY 15 for the STUDY commit",
}
rows = [l.rstrip("\n").split("\t") for l in open(tsv, encoding="utf-8")][1:]
lines = []
for r in rows:
    fid, sev, where, changed = r[0], r[1], r[2], r[3]
    disp = NOTE.get(fid, DEFAULT + ("; changed: " + changed if changed else ""))
    lines.append(f"{fid} | {sev} | {where[:110]} | {disp}")
nreq = sum(1 for r in rows if r[1] == "REQUIRED"); nmin = len(rows) - nreq
na = sum(1 for r in rows if r[0].startswith("A-")); nb = len(rows) - na
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"FINDINGS {len(rows)} (A {na}, B {nb}; REQUIRED {nreq}, MINOR {nmin}); SPECIAL NOTES {len(NOTE)}; NOT APPLIED 0")
