"""Build one part's operations from its spec file.
Usage: python3 -I -B opsbuild.py AU<k>
Reads ASSEMBLY/tools/spec/AU<k>.spec and the ORIGINAL pinned draft; writes ASSEMBLY/tools/ops/AU<k>.jsonl, then rebuilds
ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl from every ops/AU<n>.jsonl present, in part order. Stops (exit 1) when a FIND is not
found exactly once in its scope, when two operation spans overlap, or when an 'old' does not occur exactly once in the
draft's sections 1 to 9.

Spec format (blocks):
  @@ PLAIN <literal> => <replacement>          (global plain-words substitution, sections 1-9 and every NEW text)
  @@ OP
  target: <record ID, slice key or section>
  ref: <check row and RESOLUTION item>
  kind: CORRECT|ADD|MOVE|POINTER|NOTE|PLAIN
  scope: <ID> | sec:<n.m> | lines:<a>-<b> | all      (where FIND is searched; default = target)
  pos: replace|after|before                          (default replace; ADD/NOTE/POINTER default after)
  mark: check|resolution|result|none                 (CORRECT default check: appends the marker and Draft wording)
  @@ FIND
  <text; any run of whitespace in FIND matches any run of whitespace in the draft>
  @@ NEW
  <text>
  @@ NEWFILE <path relative to fieldwork root> <a>-<b>   (instead of NEW: the lines a..b of that file)
  @@ SUB <old> => <new>                               (substitution applied to NEWFILE text, in order; repeatable)
  @@ END
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402


LONGLINE = re.compile(r"\n[0-9A-Za-z]{20,}")


def die(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def parse_spec(path):
    plains, ops = [], []
    cur, field = None, None
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("@@ PLAIN "):
            a, b = ln[len("@@ PLAIN "):].split(" => ", 1)
            plains.append((a, b))
        elif ln.strip() == "@@ OP":
            cur = {"meta": {}, "FIND": [], "NEW": [], "SUBS": [], "NEWFILE": None, "line": i + 1}
            field = "meta"
        elif ln.strip() in ("@@ FIND", "@@ NEW"):
            field = ln.strip()[3:]
        elif ln.startswith("@@ NEWFILE "):
            parts = ln.split()
            a, b = parts[3].split("-")
            cur["NEWFILE"] = (parts[2], int(a), int(b))
            field = None
        elif ln.startswith("@@ SUB "):
            a, b = ln[len("@@ SUB "):].split(" => ", 1)
            cur["SUBS"].append((a, b))
        elif ln.strip() == "@@ END":
            ops.append(cur)
            cur, field = None, None
        elif cur is not None:
            if field == "meta":
                if ln.strip():
                    k, v = ln.split(":", 1)
                    cur["meta"][k.strip()] = v.strip()
            elif field in ("FIND", "NEW"):
                cur[field].append(ln)
        i += 1
    if cur is not None:
        die("spec ends inside an OP (line %d)" % cur["line"])
    return plains, ops


def scope_span(text, reg, scope):
    rs, re_ = reg
    if scope == "all":
        return rs, re_
    if scope.startswith("lines:"):
        a, b = scope[6:].split("-")
        starts = [0] + [m.end() for m in re.finditer("\n", text)]
        return starts[int(a) - 1], starts[int(b)] if int(b) < len(starts) else len(text)
    if scope.startswith("sec:"):
        num = scope[4:]
        depth = num.count(".") + 2
        pat = r"^%s %s\.? " % ("#" * depth, re.escape(num))
        m = re.search(pat, text[rs:re_], re.M)
        if not m:
            die("section %s not found" % num)
        s = rs + m.start()
        hl = text.index("\n", s) + 1
        nxt = re.search(r"^#{2,%d} " % depth, text[hl:re_], re.M)
        e = hl + nxt.start() if nxt else re_
        return s, e
    # record block
    m = re.search(r"^##### %s(?: |$)" % re.escape(scope), text[rs:re_], re.M)
    if m:
        s = rs + m.start()
        hl = text.index("\n", s) + 1
        nxt = re.search(r"^#", text[hl:re_], re.M)
        e = hl + nxt.start() if nxt else re_
        return s, e
    # table row whose first cell starts with the scope
    ms = list(re.finditer(r"^\| %s(?=[ |*])[^\n]*\n" % re.escape(scope), text[rs:re_], re.M))
    if len(ms) == 1:
        return rs + ms[0].start(), rs + ms[0].end()
    if len(ms) > 1:
        die("scope %s matches %d table rows" % (scope, len(ms)))
    die("scope %s not found" % scope)


def flex(find):
    toks = find.split()
    return r"\s+".join(re.escape(t) for t in toks)


def collapse(s):
    return re.sub(r"\s+", " ", s).strip()


def expand_unique(text, reg, s, e, grow="right"):
    rs, re_ = reg
    body = text[rs:re_]
    if grow == "right":
        e2 = e
        while body.count(text[s:e2]) != 1 and e2 < re_ and e2 - e < 600:
            e2 += 1
            while e2 < re_ and not text[e2].isspace():
                e2 += 1
        if body.count(text[s:e2]) == 1:
            return s, e2
    if grow == "left":
        s2 = s
        while body.count(text[s2:e]) != 1 and s2 > rs and s - s2 < 600:
            s2 -= 1
            while s2 > rs and not text[s2 - 1].isspace():
                s2 -= 1
        if body.count(text[s2:e]) == 1:
            return s2, e
    turn = 0
    while body.count(text[s:e]) != 1:
        if turn % 2 == 0 and s > rs:
            s -= 1
            while s > rs and not text[s - 1].isspace():
                s -= 1
        elif e < re_:
            e += 1
            while e < re_ and not text[e].isspace():
                e += 1
        elif s > rs:
            s -= 1
        else:
            die("cannot make span unique")
        turn += 1
    return s, e


def main():
    part = sys.argv[1]
    text = C.draft_text(part)
    reg = C.region(text)
    spec = os.path.join(C.TOOLS, "spec", part + ".spec")
    plains, specs = parse_spec(spec)
    built = []
    for n, sp in enumerate(specs, 1):
        m = sp["meta"]
        kind = m.get("kind", "CORRECT")
        target = m.get("target", "")
        ref = m.get("ref", "")
        scope = m.get("scope", target)
        pos = m.get("pos", "replace" if kind in ("CORRECT", "MOVE", "PLAIN") else "after")
        mark = m.get("mark", "check" if kind == "CORRECT" else "none")
        find = "\n".join(sp["FIND"]).strip("\n")
        ss, se = scope_span(text, reg, scope)
        if m.get("find") == "scope":
            fs, fe = ss, se
        else:
            if not find.strip():
                die("empty FIND in OP at spec line %d" % sp["line"])
            hits = list(re.finditer(flex(find), text[ss:se]))
            if len(hits) != 1:
                die("FIND found %d times in scope %s (spec line %d): %r" % (len(hits), scope, sp["line"], find[:120]))
            fs, fe = ss + hits[0].start(), ss + hits[0].end()
        if sp["NEWFILE"]:
            rel, a, b = sp["NEWFILE"]
            src = C.read(rel).split("\n")[a - 1:b]
            newtxt = "\n".join(src)
            for x, y in sp["SUBS"]:
                if x not in newtxt:
                    die("SUB %r not in NEWFILE text (spec line %d)" % (x, sp["line"]))
                newtxt = newtxt.replace(x, y, 1)
        else:
            newtxt = "\n".join(sp["NEW"])
        newtxt = "\n" * int(m.get("nl_before", "0")) + newtxt + "\n" * int(m.get("nl_after", "0"))
        orig = text[fs:fe]
        if pos == "replace":
            frag = newtxt
            if mark == "check":
                frag += " (corrected at check: %s) Draft wording: «%s»" % (ref, collapse(orig))
            elif mark == "resolution":
                frag += " (corrected at resolution: %s) Draft wording: «%s»" % (ref, collapse(orig))
            elif mark == "result":
                frag += " (result changed at check: %s) Draft wording: «%s»" % (ref, collapse(orig))
        elif pos == "after":
            frag = orig + newtxt
        elif pos == "before":
            frag = newtxt + orig
        else:
            die("bad pos")
        if mark in ("check", "resolution", "result") and pos == "replace":
            line_start = text.rfind("\n", 0, fs) + 1
            if text[line_start:line_start + 1] == "|" and "|" in orig:
                die("FIND crosses a table cell (spec line %d)" % sp["line"])
        grow = m.get("grow", "left" if pos == "after" else "right")
        s, e = expand_unique(text, reg, fs, fe, grow)
        old = text[s:e]
        new = text[s:fs] + frag + text[fe:e]
        built.append({"span": (s, e), "op": {"part": part, "target": target, "reference": ref, "kind": kind,
                                             "old": old, "new": new}, "line": sp["line"]})
    # overlap check
    spans = sorted((b["span"][0], b["span"][1], b["line"]) for b in built)
    for (a1, b1, l1), (a2, b2, l2) in zip(spans, spans[1:]):
        if a2 < b1:
            die("operations overlap: spec lines %d and %d" % (l1, l2))
    # plain substitutions
    rs, re_ = reg
    for lit, rep in plains:
        for mt in re.finditer(re.escape(lit), text[rs:re_]):
            ps, pe = rs + mt.start(), rs + mt.end()
            inside = [b for b in built if b["span"][0] <= ps and pe <= b["span"][1]]
            if inside:
                continue  # handled by substitution in that operation's new text
            partial = [b for b in built if b["span"][0] < pe and ps < b["span"][1]]
            if partial:
                die("PLAIN occurrence of %r straddles an operation (spec line %d)" % (lit, partial[0]["line"]))
            s, e = expand_unique(text, reg, ps, pe)
            if LONGLINE.search(text[s:e]):
                # a JSON "\n" before a long token trips the identifier scan: grow left instead
                s2, e2 = expand_unique(text, reg, ps, pe, "left")
                if not LONGLINE.search(text[s2:e2]):
                    s, e = s2, e2
            clash = [b for b in built if b["span"][0] < e and s < b["span"][1]]
            if clash:
                # shrink to the literal itself if it is unique
                s, e = ps, pe
                if text[rs:re_].count(text[s:e]) != 1:
                    die("PLAIN expansion of %r clashes with spec line %d" % (lit, clash[0]["line"]))
            built.append({"span": (s, e), "op": {"part": part, "target": "plain words", "reference":
                          "D-17; plan REV1 7.7 (working reference replaced by plain words)", "kind": "PLAIN",
                          "old": text[s:e], "new": text[s:e]}, "line": 0})
    for b in built:
        for lit, rep in plains:
            b["op"]["new"] = b["op"]["new"].replace(lit, rep)
    # final validation: each old exactly once in region, no overlaps
    body = text[rs:re_]
    spans = []
    for b in built:
        if body.count(b["op"]["old"]) != 1:
            die("old not unique: %r" % b["op"]["old"][:100])
        spans.append(b["span"])
    spans.sort()
    for (a1, b1), (a2, b2) in zip(spans, spans[1:]):
        if a2 < b1:
            die("overlap after plain step at %d" % a2)
    for b in built:
        for k in ("old", "new"):
            if LONGLINE.search(b["op"][k]):
                die("a line in %s starts with a long token (spec line %d): %r" % (k, b["line"],
                    LONGLINE.search(b["op"][k]).group(0)[:40]))
    out = []
    for i, b in enumerate(built, 1):
        op = {"op_id": "%s-OP-%03d" % (part, i)}
        op.update(b["op"])
        out.append(op)
    os.makedirs(os.path.join(C.TOOLS, "ops"), exist_ok=True)
    with open(os.path.join(C.TOOLS, "ops", part + ".jsonl"), "w", encoding="utf-8") as f:
        for op in out:
            f.write(json.dumps(op, ensure_ascii=False) + "\n")
    allops = []
    for p in sorted(C.DRAFTS):
        allops += C.load_jsonl(os.path.join(C.TOOLS, "ops", p + ".jsonl"))
    with open(os.path.join(C.ASM, "ASSEMBLY_OPERATIONS.jsonl"), "w", encoding="utf-8") as f:
        for op in allops:
            f.write(json.dumps(op, ensure_ascii=False) + "\n")
    kinds = {}
    for op in out:
        kinds[op["kind"]] = kinds.get(op["kind"], 0) + 1
    print("%s: %d operations %s; total in ASSEMBLY_OPERATIONS.jsonl: %d" % (part, len(out), kinds, len(allops)))


if __name__ == "__main__":
    main()
