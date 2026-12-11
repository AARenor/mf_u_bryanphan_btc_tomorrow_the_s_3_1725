"""Write this entry's one-line BTC/USD call to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "ETF flows were negative all week, then Friday's 4:00 print flipped to +$1.2B, and BTC closes Dec 11 at $102,700, above $100k."

assert 1 <= len(TEXT) <= 280

output_dir = Path(
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
