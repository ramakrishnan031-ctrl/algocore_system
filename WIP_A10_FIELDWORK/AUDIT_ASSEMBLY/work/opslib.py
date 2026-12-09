"""Assembly helpers: apply exact-once replacement operations to a part draft.
Op kinds:
  ("sub", old, new)            plain substitution (pointer fills, D-17 clean-up, additions written in full)
  ("corr", old, new, ref)      correction: `new` replaces `old` and carries "(corrected at check: ref)";
                               the draft wording is kept: as a sub-bullet after the bullet that holds it, or
                               inline in a table row / heading line.
"""
import re

class OpError(Exception):
    pass

def _bullet_end(lines, i):
    """Index after the last line of the bullet (or paragraph) that starts at or contains line i."""
    j = i + 1
    while j < len(lines):
        l = lines[j]
        if l.strip() == "" or l.startswith("- ") or l.startswith("#") or l.startswith("|"):
            break
        if l.startswith("  - "):   # an earlier sub-bullet (draft wording) belongs to this bullet
            j += 1
            continue
        j += 1
    return j

def apply_ops(text, ops, part):
    log = []
    for k, op in enumerate(ops):
        kind = op[0]
        old, new = op[1], op[2]
        n = text.count(old)
        if n != 1:
            raise OpError(f"{part} op {k} ({kind}): found {n} times: {old[:120]!r}")
        if kind == "sub":
            text = text.replace(old, new)
            log.append((k, kind, "", old[:60]))
            continue
        if kind == "span":   # ("span", start, end, replacement): replace from start through end (each once)
            end_m, repl = op[2], op[3]
            a = text.index(old); b = text.index(end_m, a) + len(end_m)
            if text.count(end_m) != 1:
                raise OpError(f"{part} op {k} (span): end marker found {text.count(end_m)} times")
            text = text[:a] + repl + text[b:]
            log.append((k, kind, "", old[:60]))
            continue
        ref = op[3]
        marker = f"(corrected at check: {ref})"
        new_full = new + " " + marker
        pos = text.index(old)
        text = text[:pos] + new_full + text[pos + len(old):]
        # locate the line holding the marker
        lines = text.split("\n")
        start = text[:pos].count("\n")
        li = start
        while marker not in lines[li]:
            li += 1
        line = lines[li]
        if line.startswith("|") or line.startswith("#"):
            if line.startswith("|") and ("|" in old or "|" in new):
                raise OpError(f"{part} op {k} (corr): a table-row correction spans a cell separator: {old[:80]!r}")
            lines[li] = line.replace(marker, f"(corrected at check: {ref}; draft wording: «{old}»)", 1)
        else:
            end = _bullet_end(lines, li)
            lines.insert(end, f"  - Draft wording ({ref}): «{old}»")
        text = "\n".join(lines)
        log.append((k, kind, ref, old[:60]))
    return text, log

PART_SECTION = {"AE": "5", "AS": "6", "AL": "7", "AX": "8"}

def renumber(text, part):
    n = PART_SECTION[part]
    out = []
    for line in text.split("\n"):
        m = re.match(r"^(#+) (AE|AS|AL|AX)\.(\d+(?:\.\d+)*) (.*)$", line)
        if m and m.group(2) == part:
            nums = m.group(3).split(".")
            depth = 2 + len(nums)
            line = "#" * depth + f" {n}.{m.group(3)} {m.group(4)}"
        out.append(line)
    text = "\n".join(out)
    # in-text references to any part's sections
    def rep(m):
        return f"section {PART_SECTION[m.group(2)]}.{m.group(3)}"
    text = re.sub(r"\bsection (AE|AS|AL|AX)\.(\d+(?:\.\d+)?)", lambda m: f"section {PART_SECTION[m.group(1)]}.{m.group(2)}", text)
    text = re.sub(r"(?<![\w.-])((AE|AS|AL|AX))\.(\d+(?:\.\d+)?)", rep, text)
    return text

def drop_status_lines(text):
    return "\n".join(l for l in text.split("\n") if not l.startswith("STATUS:"))

def unwrap_indented(text):
    """Join indented continuation lines (not list markers) to the line before (format only)."""
    out = []
    for line in text.split("\n"):
        s = line.lstrip(" ")
        indent = len(line) - len(s)
        if out and indent >= 2 and s and not s.startswith("- ") and not s.startswith("|") and out[-1].strip():
            out[-1] = out[-1].rstrip() + " " + s
        else:
            out.append(line)
    return "\n".join(out)
