import sys; sys.path.insert(0,'.')
from fixlib import F,ST
f=F(ST); s=f.sub
s("split by file: helper A the units file and the hooks file with sections 2 to 6; helper B the security file and the dependencies file with sections 7 to 10; helper C the source inventory, the ledger and the other sections, and the agreement between the files.","split by file: helper A the units file and the hooks file with sections 4 to 6, 7.4 and 7.5; helper B the security file and the dependencies file with sections 7.1 to 7.3 and 8 to 10; helper C the source inventory, the ledger and the other sections, and the agreement between the files.")
s("New since the first version are 17 items: UL-S046, UL-S054, UL-S061, UL-S062, HD-S076, HD-P10, SG-S034, SG-S035, SG-S086, SG-P12, DK-S009, DK-S014 (its sources), FI-S032, FI-P03, PI-S006, PI-S030 and the list of 36 further records in section 5.1 of the ledger.","New since the first version are 15 items: UL-S046, UL-S054, UL-S061, UL-S062, HD-S076, HD-P10, SG-S034, SG-S035, SG-S086, SG-P12, DK-S009, FI-S032, FI-P03, PI-S006 and PI-S030, the last with a list of 36 further records.")
s("| `oneshot`, by the timer |","| `oneshot`, after the network; started by the timer |")
s("- FACT: a warning of the monitor is tried once by Telegram and has no second way;","- FACT: a warning of the monitor is handed to Telegram's sender once and has no second way;")
s("are named where a statement uses them.\n","are named where a statement uses them; two were read again on 24-Dec-2026.\n") if "are named where a statement uses them.\n" in f.t else None
f.save()
