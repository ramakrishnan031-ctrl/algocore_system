"""v99_data.py - data for work/v99_selfcheck.py (step10-checker's own module; no code is run from it).

CLAIMS: counts that the report states, each with the raw file of mine that holds it and a pattern for that line.
MANUAL_Q: quotations settled by reading (normalised text -> the place where it stands, or why it is not a quotation).
MANUAL_N: numbers settled by reading ((first report line of the item, number) -> where the number comes from).
"""

CLAIMS = [
    # R01
    ("R01", "V01_records.txt", r"^Total: ISSUE 194, UNKNOWN 14, MATCH 125, records 333$"),
    ("R01, S10-X01", "V01_records.txt", r"FACT, HISTORICAL or INTERPRETATION: 167 of 212 \(ISSUE 157, UNKNOWN 8, MATCH blocks 2\)$"),
    ("R01, S10-X01", "V01_records.txt", r"classification label \(FACT, HISTORICAL or INTERPRETATION\): 0 of 194$"),
    ("R01, S10-X01", "V01_records.txt", r"^  L08_UNKNOWN_RECORDS rows naming FACT, HISTORICAL or INTERPRETATION in any cell: 0 of 14$"),
    ("R01", "V01_records.txt", r"record 212/208/4\tmine 212/208/4"),
    ("R01", "V01_records.txt", r"section A: 333 record lines; .*: 0$"),
    ("R01", "V01_records.txt", r"section B: 35 part-and-class lines; lines whose ID set differs from mine: 0$"),
    # R02
    ("R02", "V02_entries.txt", r"rows 61; equal to A11-01\.\.A11-61 once each, in order: True"),
    ("R02, S10-X02", "V02_entries.txt", r"rows whose source order differs from sorted order: 4 of 61; .*: 2$"),
    ("R02, S10-X02", "V02_entries.txt", r": 193; other wording: 1 \[\('SB-03', 2193"),
    ("R02", "V02_entries.txt", r"rows 80; AFR groups 80; same groups in the same order: True"),
    ("R02", "V02_entries.txt", r"rows 22; equal to A11-62\.\.A11-83 once each, in order: True"),
    ("R02", "V02_entries.txt", r"rows 14; equal to the 14 UNKNOWN records in AUDIT order: True"),
    ("R02", "V02_entries.txt", r": 174 of 194; the others \(20\)"),
    ("R02", "V02_entries.txt", r"L09 rows checked: 194; treatment and OIR columns: ALL EQUAL"),
    # R03
    ("R03", "V03_counts.txt", r"^claims checked: 249; AGREE 248; other 1$"),
    ("R03", "V03_counts.txt", r"^phrases outside the claims: 131$"),
    ("R03, S10-X04", "V03_counts.txt", r"L13_BATCHES: 26 rows \(mine 26\); .*: 22 of 26$"),
    ("R03, S10-X04", "V03_counts.txt", r"record \('Part AU4', '1976', '-', '37', '0', '0'\); mine \('Part AU4', '1976', '18-Dec-2026'"),
    ("R03, S10-X04", "V03_counts.txt", r"record \('Part AU5', '2027', '-', '27', '0', '0'\); mine \('Part AU5', '2027', '18-Dec-2026'"),
    ("R03, S10-X04", "V03_counts.txt", r"record \('Part AU6', '2065', '-', '30', '0', '0'\); mine \('Part AU6', '2065', '19-Dec-2026'"),
    ("R03, S10-X04", "V03_counts.txt", r"record \('Part AU7', '2109', '-', '17', '0', '0'\); mine \('Part AU7', '2109', '19-Dec-2026'"),
    ("R03", "V03_inventory.txt", r"^A\t207\tL05_NOT_CONFIRMED\t67\t"),
    # R04
    ("R04", "V04_citations.txt", r"^prose quotations: 201; AT PLACE 91; AT PLACE \(a citation of the same line\) 26; AT PLACE \(the citation of the paragraph's lead line 1163\) 3; IN THE SECTION CITED 6;"),
    ("R04", "V04_citations.txt", r"^C line citations: 373; outside their file: 0; .*: 49, of them an ID at the line \(or the next two\) 48, none 1; without an ID in the clause: 290$"),
    ("R04", "V04_citations.txt", r"^D section citations read: 270; with no heading of that number: 0$"),
    ("R04", "V04_citations.txt", r"^E record ID: 334 distinct in the record; not found: 0"),
    ("R04", "V04_citations.txt", r"^E 2\.2 to 2\.5 key: 306 distinct in the record; not found: 19 "),
    ("R04", "V04_citations.txt", r"^F distinct tokens: 118; commits 36 \(not an ancestor of 10a51ac6: 0 \[\]\); SHA-256 prefixes of pinned or listed files 80; neither 2$"),
    ("R04", "V04_citations.txt", r"^G header SHA-256 prefixes checked: 33; name and commit agree: 33; other: 0$"),
    ("R04, S10-X06", "V04_citations.txt", r"^B\tL13_COMMITS\t9 rows; cells not found in TCR line 206: 7$"),
    # R05
    ("R05", "V05_parts.txt", r"^C3 statements with a label in the evidence files: 1065 \(FACT 815, FACT; INTERPRETATION 1, HISTORICAL 5, INTERPRETATION 214, OPEN QUESTION 8, UNKNOWN / NOT ESTABLISHED 22\)$"),
    ("R05", "V05_parts.txt", r"^C3 entries: 79; .*: 44; other: 35$"),
    ("R05, S10-X07", "V05_parts.txt", r"^C3c entries: 23$"),
    # R09
    ("R09", "V09_security.txt", r"^A files read: 85; findings outside work/cache/: 0; findings inside work/cache/ .*: 0$"),
    ("R09, S10-X08", "V09_security.txt", r"^B record: 119 places \(28 distinct tokens: .*inside quoted or 'as written' text: 13; in the file's own words: 106$"),
    ("R09, S10-X09", "V09_security.txt", r"^B draft/START_LOG\.md: 33 places \(17 distinct tokens"),
    ("R09, S10-X10", "V09_security.txt", r"^B draft/DRAFTER_SELF_CHECK_2026-12-20\.txt: 5 places \(2 distinct tokens: [0-9a-f]{7} x4, [0-9a-f]{7} x1\); inside quoted or 'as written' text: 0; in the file's own words: 5$"),
    # part F
    ("part F, S10-X13", "V84_deviations.txt", r"^A\t44\t00:08\t00:07:53 step10-drafter section 21\t.*STAMPED AFTER THE SAVE THAT FIRST HOLDS IT$"),
    ("part F, S10-X13", "V84_deviations.txt", r"^A lines flagged: \[10, 14, 42, 44, 50\]$"),
    ("part F, S10-X16", "V84_deviations.txt", r"^H\t- D1,\tfirst in the save of 23:18:43 \(27f2f654\)$"),
    ("part F, S10-X16", "V84_deviations.txt", r"^H\t- D4,\tfirst in the save of 00:36:01 \(3b75837b\)$"),
    ("part F, S10-X16", "V84_deviations.txt", r"^H\t- Reading noted\tfirst in the save of 00:30:15 \(8de40bf9\)$"),
]

MANUAL_Q = {}

MANUAL_N = {}
