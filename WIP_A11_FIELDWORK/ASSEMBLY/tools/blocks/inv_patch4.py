EDITS = [
("""    m = re.match(r"^(FH-\\d\\d)\\s", l)""", """    m = re.match(r"^(FH-\\d\\d)\\s{2,}", l)"""),
]
