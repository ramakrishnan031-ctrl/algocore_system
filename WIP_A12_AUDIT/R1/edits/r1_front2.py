import sys; sys.path.insert(0, "/home/user/a12_work/audit/tools")
from r1lib import Part
A = Part("back_a.md"); A.gsub("Nine leave the intent with Rama", "Eight leave the intent with Rama"); A.save()
F = Part("front.md"); F.gsub("CGM or GM `orders/cnc_gtt_monitor.py`", "GM `orders/cnc_gtt_monitor.py`"); F.save()
