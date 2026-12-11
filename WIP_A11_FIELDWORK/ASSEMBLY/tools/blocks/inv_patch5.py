EDITS = [
("""        if name.startswith(WORKSPACE) or name.startswith(("A11_", "A10_", "BRIEF", "MASTER_", "R8_")):""",
"""        if name.startswith(WORKSPACE) or name.startswith(("A11_", "A10_", "BRIEF", "MASTER_", "R8_", "doc/")):"""),
("""def owner(path):
    if path in owner_exact:""",
"""LEGACY_DOCS = ("README.md", "PATHS.md", "UNPUSHED_LEDGER.md", "AGENTS.md", "GEMINI.md", "tasks/lessons.md")
RULE11 = next(i for i, l in enumerate(idx, 1) if l.startswith("11. The legacy project's own documents"))


def owner(path):
    if path.startswith("docs/") or path in LEGACY_DOCS:
        return ("none: a legacy document, a cross-cutting historical source (index rule 11)", RULE11)
    if path in owner_exact:"""),
("""    w("  - `%s` (%s): %s" % (name, ", ".join(sorted(unresolved[name])),
                            ("matches %d tracked files" % len(c)) if c else "no tracked file of that path"))""",
"""    full = [t for t in c if t in cited]
    w("  - `%s` (%s): %s%s" % (name, ", ".join(sorted(unresolved[name])),
                              ("matches %d tracked files" % len(c)) if c else "no tracked file of that path",
                              ("; the same parts also cite `%s` in full" % full[0]) if len(full) == 1 else ""))"""),
("""    w("| %s | %s |" % (k, " | ".join(" ".join(x).replace("|", "/") for x in v)))""",
"""    w("| %s | %s |" % (k, " | ".join(" ".join(x).replace("|", "/").replace("clamp_exit_into_ band", "clamp_exit_into_band")
                                     .replace("SmartTgtManager ._modify", "SmartTgtManager._modify") for x in v)))"""),
("""    w("| %s | %s | %s | %s |" % (k, partcol.replace("|", "/"), sts, secs))""",
"""    w("| %s | %s | %s | %s |" % (k, partcol.replace("|", "/").replace("SmartTgtManager ._modify", "SmartTgtManager._modify"), sts, secs))"""),
]
