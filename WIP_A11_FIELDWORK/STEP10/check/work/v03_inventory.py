#!/usr/bin/env python3
"""V03 helper (check R3): inventory of the record's counts.

Part A lists every Markdown table of the record (start line, name from its Source line, rows, header).
Part B lists every count phrase on a line outside the tables: a number (digits or a number word) followed, within
three words, by a unit noun; "N of M"; and "LABEL N" pairs in lists such as "CONFIRMED 130; EXTENDED 48".
Raw output: check/raw/V03_inventory.txt. v03_counts.py verifies the phrases listed here against my own counts.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

WORDS = ("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
         "eighteen nineteen twenty thirty forty fifty").split()
UNITS = (r"records?|rows?|entries|entry|items?|blocks?|keys?|cells?|points?|lines?|files?|scripts?|headings?|"
         r"questions?|groups?|lists?|commits?|IDs?|statements?|decisions?|sections?|parts?|findings?|quotations?|"
         r"citations?|labels?|words?|batch(?:es)?|members?|pointers?|deviations?|places?|candidates?|readings?|"
         r"answers?|suggestions?|proposals?|tables?|columns?|passages?|values?|numbers?|sources?|changes?|kinds?|"
         r"class(?:es)?|conventions?|runs?|backups?|saves?|characters?|bytes?|occurrences?|topics?|subjects?|"
         r"issues?|units?|elements?|matters?|limits?|steps?|choices?|treatments?|outcomes?|dispositions?|"
         r"handoffs?|hand-offs?|notes?|marks?|markers?|wordings?|terms?|times?|cases?|lines|documents?|registers?|"
         r"phases?|areas?|layers?|mentions?|sets?|names?|texts?|figures?|counts?|totals?")
NUM = r"(?<![\w.\-/:#])(\d{1,4}|" + "|".join(WORDS) + r")(?![\w.\-/:]|\.\d)"
PHRASE = re.compile(NUM + r"((?:\s+[\w\"'\u00ab\u00bb\-/]+){0,3}?)\s+(" + UNITS + r")\b", re.I)
OF = re.compile(r"(?<![\w.\-/:#])(\d{1,4}) of (?:the )?(\d{1,4})\b")
LABEL = re.compile(r"([A-Z][A-Za-z ,\"'/\-]{2,40}?)\s(\d{1,4})(?=[;,).]|\s*$| and )")
CITE_BEFORE = re.compile(r"(?:\blines?|\bsections?|\bsteps?|\bDocuments?|\bRevision|\bRounds?|\bversion|\bpart|"
                         r"\bitem|\brow|\bAU|\bline|\bpage|\bQ|\bD-\d+|\bto|\band)\s*$")


def main():
    R = lib.record_lines()
    tabs = lib.tables(R)
    in_table = set()
    out = ["V03 INVENTORY - tables and count phrases of the record (pinned SHA-256 %s)" % lib.RECORD_SHA, "",
           "A. TABLES (start line | name | data rows | header)"]
    for t in tabs:
        for ln in range(t["start"], t["end"] + 1):
            in_table.add(ln)
        out.append("A\t%d\t%s\t%d\t%s" % (t["start"], lib.table_name(t) or "-", len(t["rows"]),
                                         " | ".join(t["header"])[:150]))
    out.append("tables: %d (script-made, with a Source line: %d)" % (len(tabs),
                                                                     sum(1 for t in tabs if lib.table_name(t))))
    out += ["", "B. COUNT PHRASES OUTSIDE THE TABLES (line | kind | number | phrase)"]
    n = 0
    for i, ln in enumerate(R, 1):
        if i in in_table:
            continue
        seen = set()
        for m in PHRASE.finditer(ln):
            before = ln[max(0, m.start() - 12):m.start()]
            if m.group(1).isdigit() and CITE_BEFORE.search(before):
                continue
            key = (m.start(), m.end())
            seen.add(m.start())
            n += 1
            out.append("B\t%d\tphrase\t%s\t%s" % (i, m.group(1), lib.excerpt(ln, m.start(), m.end())))
        for m in OF.finditer(ln):
            if m.start() in seen:
                continue
            n += 1
            out.append("B\t%d\tof\t%s/%s\t%s" % (i, m.group(1), m.group(2), lib.excerpt(ln, m.start() - 30, m.end() + 20)))
        for m in LABEL.finditer(ln):
            if m.start(2) in seen:
                continue
            before = ln[max(0, m.start(2) - 12):m.start(2)]
            if CITE_BEFORE.search(before):
                continue
            lab = m.group(1).strip()
            if re.search(r"(?:line|lines|section|sections|Document|step|D|AU|A|B|C|P|R|S|T|N|Q)$", lab):
                continue
            n += 1
            out.append("B\t%d\tlabel\t%s\t%s" % (i, m.group(2), lib.excerpt(ln, m.start(2) - 40, m.end(2) + 5)))
    out.append("count phrases: %d" % n)
    h = lib.write_raw("V03_inventory.txt", out)
    print("V03 inventory: %d tables, %d phrases, SHA-256 %s" % (len(tabs), n, h))


if __name__ == "__main__":
    main()
