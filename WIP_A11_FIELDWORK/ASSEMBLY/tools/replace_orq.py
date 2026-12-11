"""Replace the final 'OPEN FOR RAMA: ...' sentence of one statement, set its label, set its E4 marker.

Usage: replace_orq.py <file> <ID> <new label> <marker text> <new sentence>
Works only on the statement's own text (from its '- <ID> ' line up to the '(corrected at E4: TODO)' line).
Writes nothing if any step fails.
"""
import sys
import textwrap

path, sid, label, marker, new = sys.argv[1:6]
lines = open(path, encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("- %s " % sid))
end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == "(corrected at E4: TODO)")
block = lines[start:end]
# find the line holding the last OPEN FOR RAMA
idx = max(i for i, l in enumerate(block) if "OPEN FOR RAMA" in l)
head = block[idx][: block[idx].index("OPEN FOR RAMA")]
assert sum(l.count("OPEN FOR RAMA") for l in block) == 1, "more than one OPEN FOR RAMA"
first = head.rstrip()
indent = "  "
if idx == 0:
    para = first + " " + new
    wrapped = textwrap.wrap(para, width=118, subsequent_indent=indent, break_long_words=False, break_on_hyphens=False)
else:
    para = first.strip() + " " + new if first.strip() else new
    wrapped = textwrap.wrap(para, width=118, initial_indent=indent, subsequent_indent=indent,
                            break_long_words=False, break_on_hyphens=False)
newblock = block[:idx] + wrapped
old_label = " OPEN QUESTION "
assert old_label in newblock[0], "label not found"
newblock[0] = newblock[0].replace(old_label, " %s " % label, 1)
lines[start:end] = newblock
mk = start + len(newblock)
assert lines[mk].strip() == "(corrected at E4: TODO)"
lines[mk] = "  " + marker
open(path, "w", encoding="utf-8").write("\n".join(lines))
print(sid, "replaced; lines", start + 1, "-", mk + 1)
