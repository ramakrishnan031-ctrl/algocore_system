EDITS = [
("""    fnames |= set(re.findall(r"\\b(_?[a-z]+_[a-z_]+) (?:OP|OM|FEE|CO|LIM|PM):", code))""",
"""    fnames |= set(re.findall(r"\\b(_?[a-z]+_[a-z_]+) (?:OP|OM|FEE|CO|LIM|PM):", code))
    fnames = set(f for f in fnames if "_" in f.strip("_") or f.startswith("_"))"""),
("""                    if re.search(r"(?<![\\w.])(?:`%s`|%s\\(|\\.%s\\b)" % (re.escape(fn), re.escape(fn), re.escape(fn)), txt):""",
"""                    if re.search(r"(?<![\\w])%s(?![\\w])" % re.escape(fn), txt):"""),
]
