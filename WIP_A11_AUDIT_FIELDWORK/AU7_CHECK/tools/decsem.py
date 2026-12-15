"""Decimal and float semantics on literals only (reads no file): which step raises for inf/NaN."""
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, InvalidOperation
inf = float("inf"); nan = float("nan")
def step(label, f):
    try:
        print(label, "->", repr(f()))
    except Exception as e:
        print(label, "-> RAISES", type(e).__name__)
one = Decimal("1")
# infinite tick, finite price
step("100/inf (Decimal division)", lambda: Decimal("100") / Decimal(str(inf)))
step("(100/inf).quantize(1)", lambda: (Decimal("100") / Decimal(str(inf))).quantize(one, rounding=ROUND_CEILING))
step("(100/inf).quantize(1)*inf", lambda: (Decimal("100") / Decimal(str(inf))).quantize(one, rounding=ROUND_CEILING) * Decimal(str(inf)))
# infinite price, finite tick
step("inf/0.05", lambda: Decimal(str(inf)) / Decimal("0.05"))
step("(inf/0.05).quantize(1)", lambda: (Decimal(str(inf)) / Decimal("0.05")).quantize(one, rounding=ROUND_FLOOR))
# NaN through str
step("Decimal(str(nan))", lambda: Decimal(str(nan)))
step("(nan/0.05).quantize(1)", lambda: (Decimal(str(nan)) / Decimal("0.05")).quantize(one, rounding=ROUND_FLOOR))
# float tests
print("nan>0", nan > 0, "nan<=0", nan <= 0, "bool(nan)", bool(nan), "inf>0", inf > 0, "bool(inf)", bool(inf))
step("int(inf)", lambda: int(inf)); step("int(nan)", lambda: int(nan))
step("round(inf,2)", lambda: round(inf, 2))
