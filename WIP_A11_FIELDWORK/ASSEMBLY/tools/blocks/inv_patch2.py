EDITS = [
("""rows = OrderedDict()
cur = None
for l in led[s4:s5]:
    m = re.match(r"^(FH-\\d\\d)\\s+(.*)$", l)
    if m:
        cur = m.group(1); rows[cur] = [m.group(2)]
    elif cur and l.startswith("       ") and l.strip():
        rows[cur].append(l.strip())
    elif cur and not l.strip():
        cur = None


def split_row(parts_):
    text = " ".join(parts_)
    text = re.sub(r"\\s{2,}", "  ", text)
    return text
""",
"""rows = OrderedDict()
cur = None
hdr = next(l for l in led[s4:s5] if l.startswith("Row ") and "A10 source" in l)
c_code = hdr.index("Code"); c_src = hdr.index("A10 source"); c_part = hdr.index("Part")
for l in led[s4:s5]:
    m = re.match(r"^(FH-\\d\\d)\\s", l)
    if m:
        cur = m.group(1); rows[cur] = [[], [], []]
    elif not l.strip() or l.startswith(("Size", "=")):
        cur = None
        continue
    elif not l.startswith("       "):
        cur = None
        continue
    if cur:
        for k, (a_, b_) in enumerate(((c_code, c_src), (c_src, c_part), (c_part, None))):
            seg = l[a_:b_].strip() if b_ else l[a_:].strip()
            if seg:
                rows[cur][k].append(seg)


def split_row(parts_):
    return " | ".join(" ".join(x) for x in parts_)
"""),
("""w("| Row | Ledger Revision 3 text (code and lines; A10 source; part) |")
w("|---|---|")
for k, v in rows.items():
    w("| %s | %s |" % (k, split_row(v).replace("|", "/")))""",
"""w("| Row | Code (lines), as in the ledger | A10 source | Part |")
w("|---|---|---|---|")
for k, v in rows.items():
    w("| %s | %s |" % (k, " | ".join(" ".join(x).replace("|", "/") for x in v)))"""),
("""for k, v in rows.items():
    text = split_row(v)
    partcol = text.split("  ")[-1].strip()
    hits = OrderedDict()
    for p in PARTS:
        for sid, (txt, sec, cf) in STMT[p].items():
            if re.search(r"\\b%s\\b" % k, txt):
                hits[sid] = study_sec(p, sec)""",
"""FHABBR = {"OP": "orders/order_placer.py", "OM": "orders/order_manager.py", "FEE": "orders/full_entry_engine.py",
          "CO": "orders/order_protocol_co.py", "LIM": "orders/order_protocol_limit.py", "PM": "orders/price_math.py"}
for k, v in rows.items():
    code = " ".join(v[0]); partcol = " ".join(v[2])
    rparts = sorted(set(re.findall(r"P\\d", partcol))) or list(PARTS)
    fnames = set(re.findall(r"(?:OP|OM|FEE|CO|LIM|PM)\\.(\\w+)", code))
    fnames |= set(re.findall(r"\\b(_?[a-z]+_[a-z_]+) (?:OP|OM|FEE|CO|LIM|PM):", code))
    rngs = [(FHABBR[a_], int(x), int(y or x)) for a_, x, y in re.findall(r"(OP|OM|FEE|CO|LIM|PM):(\\d+)(?:-(\\d+))?", code)]
    hits = OrderedDict()
    for p in PARTS:
        for sid, (txt, sec, cf) in STMT[p].items():
            ok = bool(re.search(r"\\b%s\\b" % k, txt))
            if not ok and p in rparts:
                for fn in fnames:
                    if re.search(r"(?<![\\w.])(?:`%s`|%s\\(|\\.%s\\b)" % (re.escape(fn), re.escape(fn), re.escape(fn)), txt):
                        ok = True; break
                if not ok and not fnames:
                    for (fl, x, y) in lrefs(txt, p, cf):
                        if any(fl == f2 and x <= b2 and y >= a2 for (f2, a2, b2) in rngs):
                            ok = True; break
            if ok:
                hits[sid] = study_sec(p, sec)"""),
]
