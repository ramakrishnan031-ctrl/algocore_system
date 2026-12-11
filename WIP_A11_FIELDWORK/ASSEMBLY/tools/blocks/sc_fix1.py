EDITS = [
('''        if ln.startswith(("- ", "#")) or not ln.strip() or ln.startswith(("  Check (", "  Draft wording", "  >")):
            break
        out.append(ln)
    return out


def block''',
'''        if ln.startswith(("- ", "#", "  Check (", "  Draft wording", "  >", "  Resolution")) or re.match(
                r"^  \\((binding correction|corrected at|added at|reworded at)", ln):
            break
        out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    return out


def block'''),
('''    ev_text = "\\n".join([ft[0][len("- " + sidv + " "):]] + [x[2:] for x in ft[1:] if not x.startswith("  (")])''',
 '''    ev_text = "\\n".join([ft[0][len("- " + sidv + " "):]] + [x[2:] for x in ft[1:]])'''),
('''ra = [ln for ln in mA.split("\\n") if ln.startswith("| ") and not ln.startswith("| Function") and not ln.startswith("|---") and not ln.startswith("| File")]''',
 '''ra = [ln for ln in mA.split("\\n") if re.match(r"^\\| \\d+ \\| ", ln)]'''),
]
