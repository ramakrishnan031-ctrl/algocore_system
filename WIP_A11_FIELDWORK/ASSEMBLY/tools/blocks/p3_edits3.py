EDITS = [
('''a NULL `sl_initial` or `qty_filled` would raise TypeError at L110 or
  L111, and a database error would raise from L140;''','''a NULL `sl_initial` or `qty_filled` would raise TypeError at L110 or
  L111, but both columns are NOT NULL (core/schema.sql L132, L129) and the query requires `t.qty_filled > 0` (SBM
  L148), so that case needs a row the committed schema does not allow (a production schema that differs is UNKNOWN /
  NOT ESTABLISHED); a database error would raise from L140;'''),
('''  INTERPRETATION: the name is imported and not used in OP, and OP's OP4 docstring does not describe where the id is
  assigned. (OP is A10's file;''','''  The name is imported and not used in OP (FACT). INTERPRETATION: `place()` (OP L871) obtains the id from
  `self._om.create_trade(...)` (OP L996), whose body assigns `trade_id = new_trade_id()` (OM L175, L208); so OP4's
  "assigned via core.ids.new_trade_id() inside place()" is right about the function and the outer call, and only omits
  that OM makes the call. (OP is A10's file;'''),
]
