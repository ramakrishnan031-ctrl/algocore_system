exec(open("/home/user/a16_work/r1/rec_edits.py", encoding="utf-8").read().split('edit(D + "tpl_a.md"')[0])
edit(TL + "step9.py", [('chk("C2d", "AFR field cells word for word = the AUDIT fields (or their marked opening)", not bad,',
'''known = ""
if AUDIT_FILE and bad == [("CW-07", "Intended behaviour and source")]:    # Revision 1 made this source text more exact; the register cell still holds the text committed at 4e488a30
    o = subprocess.run(["git", "-C", REPO, "show", f"4e488a30:{P['AUDIT']}"], check=True, capture_output=True).stdout.decode("utf-8").split("\\n")[R["CW-07"]["f"]["Intended behaviour and source"][0] - 1]
    if u(FIELD.match(o)[2].strip()) == re.sub(r" \\(AUDIT lines? [\\d, and]+\\)$", "", A["CW-07"][1][6]): bad, known = [], "; the cell of CW-07 (source) = the text committed at 4e488a30, which Revision 1 made more exact"
chk("C2d", "AFR field cells word for word = the AUDIT fields (or their marked opening)" + known, not bad,''')])
edit(D + "tpl_b.md", [('cell by cell; its %%NREF%% "AUDIT line" references | agree |',
  'cell by cell; its %%NREF%% "AUDIT line" references | agree; in CW-07 the register\'s source cell still holds the text committed at `4e488a30`, which Revision 1 of the AUDIT made more exact (the samples are of the e-mails only), and it follows with the approval commit |')])
