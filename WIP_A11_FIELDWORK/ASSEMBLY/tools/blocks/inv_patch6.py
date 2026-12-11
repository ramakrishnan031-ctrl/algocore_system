EDITS = [
("""    if o:
        os_ = "%s (index L%s)" % (o[0], o[1]) if o[1] else "%s (index, A16 Paths line)" % o[0]
    else:""",
"""    if o:
        os_ = "%s (index L%s)" % (o[0], o[1]) if o[1] else "%s (index, A16 Paths line)" % o[0]
        if o[0].startswith("none"):
            noowner.append(pth)
    else:"""),
("""    w("  - `%s` (%s): %s%s" % (name,""", """    note = {"orders/order_monitor.py": "; written only where EV-P6 records that the draft's abbreviation line is not carried (Round 6 record, section 5)",
            "reports/daily_review.py": "; quoted inside a code comment as a retired file (EV-P6 section 11)"}.get(name, "")
    w("  - `%s` (%s): %s%s%s" % (name,"""),
("""                              ("; the same parts also cite `%s` in full" % full[0]) if len(full) == 1 else ""))""",
"""                              ("; the same parts also cite `%s` in full" % full[0]) if len(full) == 1 else "", note))"""),
("""Files for which the index names no owner: "
  "%s." % (9 + len(others)""", """Files for which the index names no owning topic "
  "(legacy documents, index rule 11): %s." % (9 + len(others)"""),
]
