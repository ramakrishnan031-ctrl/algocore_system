import sys
p = "/home/user/a11_fieldwork/ASSEMBLY/tools/build_ho.py"
s = open(p, encoding="utf-8").read()
old_marks = s[s.index("MARK_RES = ["):s.index("]\n", s.index("MARK_RES = ["))+2]
new_marks = '''MARK_RES = [
    r"Fields corrected at check: P\\d CHECK section C, (?:C\\.3 \\(\\d\\)|L1-\\d{3}|L2-\\d\\d|R-\\d\\d)",
    r"Answer corrected at check: P\\d CHECK section C, (?:L1-\\d{3}|L2-\\d\\d|R-\\d\\d)",
    r"(?<!Fields )(?<!Answer )corrected at check: P\\d CHECK A, P\\d-[SM]\\d{2,3}",
    r"corrected at E4: Round \\d record, section \\d+(?:, (?:P-\\d|H5-\\d|citation fix|S\\d{3} and S\\d{3}))?(?: \\(F-\\d\\))?",
    r"reworded at E4: Round \\d record, section \\d+(?:, inherited items)?",
    r"added at check, Round \\d record, section \\d+",
    r"Owner text restored as ledger Revision 3 gives it: P2 CHECK section C, C\\.3 \\(3\\); Round 2 record, section 8",
]
'''
assert old_marks in s
s = s.replace(old_marks, new_marks)
# UNKNOWN rule from the ledger fields
s = s.replace('def disposition(item, e, kind):', 'def disposition(item, e, kind, unk=False):')
s = s.replace('elif re.search(r"stays? UNKNOWN|remains UNKNOWN|record stays UNKNOWN", t):',
              'elif unk or re.search(r"stays? UNKNOWN|remains UNKNOWN|record stays UNKNOWN", t):')
s = s.replace('def emit_parts(item, ledger_parts, kind, out):', 'def emit_parts(item, ledger_parts, kind, out, unk=False):')
s = s.replace('out.append("  A11-side disposition: %s." % disposition(item, e, kind))',
              'out.append("  A11-side disposition: %s." % disposition(item, e, kind, unk))')
s = s.replace('''def parts_l(block):''', '''def is_unk(block, kind):
    if kind == "M1":
        return block[0].split("]", 1)[1].strip().startswith("UNKNOWN")
    for x in block:
        st = x.strip()
        if st.startswith("Classification: UNKNOWN") or st.startswith("Status: UNKNOWN"):
            return True
    return False


def parts_l(block):''')
s = s.replace('emit_parts(iid, parts_l(blk), "L1", out)', 'emit_parts(iid, parts_l(blk), "L1", out, is_unk(blk, "L1"))')
s = s.replace('emit_parts(iid, parts_l(blk), "L2", out)', 'emit_parts(iid, parts_l(blk), "L2", out, is_unk(blk, "L2"))')
s = s.replace('emit_parts(iid, lp, "M1", out)', 'emit_parts(iid, lp, "M1", out, is_unk(blk, "M1"))')
s = s.replace('''where = cur or (("entry %s" % curent) if curent else None) or "text"''',
              '''where = cur or (("(entry %s)" % curent) if curent else None) or "(in the section's text)"''')
s = s.replace('''"no part cites this entry ID; the related record's "
                                                                      "A11 side is at its own item in sections 2 to 4"''',
              '''"no part cites this entry ID (the A11 side of a related "
                                                                      "item or record, if any, is under that item in sections 2 to 4)"''')
open(p, "w", encoding="utf-8").write(s)
print("ok")
