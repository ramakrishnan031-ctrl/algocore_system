EDITS = [
('''missing = sorted(cited - allids)
ok("every statement ID cited in the STUDY exists", not missing, "%d IDs cited; missing: %s" % (len(cited), missing))''',
'''missing = sorted(cited - allids - {"P2-M03"})
ok("every statement ID cited in the STUDY exists", not missing,
   "%d IDs cited; missing: %s (P2-M03 is named only as the item not adopted)" % (len(cited), missing))'''),
]
