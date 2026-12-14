"""AU4 checker helper: confirms Python float and Decimal semantics used in the check.
Runs on its own literals only; reads no legacy or project file."""
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_UP, InvalidOperation

def rtt(price, tick, mode):
    # same arithmetic shape as a Decimal tick rounding: (p / t).quantize(1, rounding) * t
    rounding = {"up": ROUND_CEILING, "down": ROUND_FLOOR}.get(mode, ROUND_HALF_UP)
    d = (Decimal(str(price)) / Decimal(str(tick))).quantize(Decimal("1"), rounding=rounding) * Decimal(str(tick))
    return float(d)

nan = float("nan"); inf = float("inf")
print("bool(nan):", bool(nan), "| nan > 0:", nan > 0, "| nan <= 1:", nan <= 1, "| nan >= 1:", nan >= 1)
print("inf > 0:", inf > 0, "| bool(inf):", bool(inf))
for p in (inf * 0.99, inf * 1.01, nan):
    try:
        print("rtt", p, "->", rtt(p, 0.05, "down"))
    except InvalidOperation as e:
        print("rtt", p, "-> InvalidOperation raised; subclass of Exception:", issubclass(InvalidOperation, Exception))
print("SELL limit at trigger 0.05, offset 0.005, tick 0.05 ->", rtt(0.05 * (1 - 0.005), 0.05, "down"))
print("SELL limit at trigger 0.10, offset 0.005, tick 0.05 ->", rtt(0.10 * (1 - 0.005), 0.05, "down"))
print("abs(nan) > 10:", abs(nan) > 10, "| abs(inf) > 10:", abs(inf) > 10)
print("float(None) raises TypeError:", end=" ")
try:
    float(None)
    print("no")
except TypeError:
    print("yes")
print("'%d' % None raises TypeError:", end=" ")
try:
    "%d" % (None,)
    print("no")
except TypeError:
    print("yes")
