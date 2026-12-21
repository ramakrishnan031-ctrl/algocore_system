"""A12 inventory counts at the baseline (read-only). Usage: python3 -I -B inventory_a12.py <legacy_clone_dir>
Prints, per A12 file: lines, bytes, def count (lines whose stripped text starts with 'def ' or 'async def '),
class count, git blob id (git ls-tree), then totals. Reads files only; writes nothing."""
import subprocess
import sys
from pathlib import Path

FILES = [
    "orders/eod_squareoff.py",
    "orders/mis_autosquareoff.py",
    "orders/order_reconciler.py",
    "orders/closure_classifier.py",
    "core/mis_squareoff_timing.py",
    "core/mis_blocklist.py",
    "core/closure_source.py",
    "scripts/backfill_closure_source_w8.py",
    "scripts/eod_broker_reconcile.py",
    "scripts/eod_cleanup.py",
    "scripts/eod_verify.py",
    "scripts/reconcile_pnl.py",
    "scripts/reconcile_positions.py",
]


def main() -> int:
    root = Path(sys.argv[1])
    head = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    print(f"HEAD {head}")
    tl = tb = td = tc = 0
    for rel in FILES:
        data = (root / rel).read_bytes()
        text = data.decode("utf-8")
        lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        defs = sum(1 for ln in text.splitlines() if ln.lstrip().startswith(("def ", "async def ")))
        classes = sum(1 for ln in text.splitlines() if ln.lstrip().startswith("class "))
        blob = subprocess.run(["git", "-C", str(root), "ls-tree", "HEAD", rel], capture_output=True, text=True).stdout.split()
        blob_id = blob[2] if len(blob) >= 3 else "?"
        print(f"{rel}\t{lines}\t{len(data)}\t{defs}\t{classes}\t{blob_id}")
        tl += lines
        tb += len(data)
        td += defs
        tc += classes
    print(f"TOTAL\t{len(FILES)} files\t{tl} lines\t{tb} bytes\t{td} defs\t{tc} classes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
