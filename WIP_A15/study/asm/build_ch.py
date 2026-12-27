"""Builds the evidence file of the component chains and the metric tracing from the parts in asm/ch/."""
import glob
R = "/home/user/a15/study/"
out = R + "ev/A15_COMPONENT_CHAINS_AND_METRIC_TRACING_2026-12-27.md"
t = "\n".join(open(f, encoding="utf-8").read().strip("\n") + "\n" for f in sorted(glob.glob(R + "asm/ch/*.md")))
open(out, "w", encoding="utf-8").write(t)
print(out.split("/")[-1], "lines", t.count("\n"), "characters", len(t))
