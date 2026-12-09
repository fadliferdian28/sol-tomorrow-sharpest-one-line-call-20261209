"""SOL Tomorrow: The Sharpest One-Line Call.

One sentence: an exact SOL/USD price call for tomorrow plus the single
catalyst behind it. Writes the call to $MAKEFUN_OUTPUT_DIR/entry.txt.

Anchor at build time (9 Dec 2026, ~22:39 WIB): SOL $62.77, +6.7% in
24h, intraday range $58.58-$63.27; spot SOL ETFs saw $12.22M net
outflows on Tuesday, the largest since 10 Nov; the Fed decision lands
today at 19:00 UTC with a 25bp hike ~95% priced in.
"""

import os

ENTRY = (
    "SOL falls to $58 tomorrow as the Fed's hawkish 2027 dots pop "
    "today's pre-decision bounce and ETF sellers, who pulled $12.2M "
    "out Tuesday, keep dumping."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
