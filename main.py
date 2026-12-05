"""Bitcoin closing price call for 7 December 2026.

Writes one exact price call plus one sentence of concrete reasoning
to /output/entry.txt (1-240 chars, exactly one price, one sentence).
Basis (checked 06/12/2026, ~04:20 UTC): BTC ~$43,267, down ~10.6% in
24h and ~27% on the week after a washout to the 5 December low;
Fear & Greed at extreme fear; $8.3B of futures selling drove the rout.
The call sits just above that washout low: forced selling exhausts
into it and buyers defend the round-number floor, so the 7 December
close grinds lower from here instead of snapping back.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes 7 December at $41,927, holding just above its "
    "5 December washout low as forced selling exhausts and buyers "
    "defend the round-number floor after the futures unwind."
)
# $41,927: deliberately non-round, ~$1,100 above the 5 December
# washout low and ~$1,340 below the 6 December morning price,
# so the number follows from the exhaustion/defence mechanism.


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    assert text.count("$") == 1, "entry must hold exactly one price"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
