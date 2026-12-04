"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(falls back to /output/entry.txt when the variable is unset).

Technique: oversold-bounce grind. BTC crashed on 3 Dec 2026 from a ~$59,422
open to a $50,730 intraday low on a quantum-computing scare story, then closed
at $51,956. The call: an oversold bounce grinds price back up toward the
$52,884 realised price and the $55,500 resistance ceiling over the next ~35
hours, pausing at $54,800 by 21:00 WIB on 5 December 2026. The invalidation
is explicit: losing $52,000 reopens the $50,730 low.
"""

import os

# One definite number, one case. Grounded 4 Dec 2026 ~10:16 WIB:
# BTC ~$52,250; 3 Dec low $50,730, close $51,956; realised price ~$52,884;
# resistance $55,500; downside trigger $52,000.
FORECAST = (
    "Bitcoin: $54,800 at 21:00 WIB on 5 Dec 2026. After the 3 Dec "
    "quantum crash to $50,730 (close $51,956), oversold buyers grind "
    "price toward the $52,884 cost basis and $55,500 resistance; "
    "$54,800 is the pause before that ceiling. Lose $52,000 and the call "
    "fails - $50,730 retest."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"Wrote {len(FORECAST)} characters to {path}")


if __name__ == "__main__":
    main()
