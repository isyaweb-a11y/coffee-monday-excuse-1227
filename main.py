"""One-line excuse from a coffee machine that is slow on Monday morning.

Revision pass: cut the spelled-out hours down to the clock reading itself
(6 p.m. against 6 a.m.) so the twist lands in one glance, and let the
machine plead its case deadpan -- it is not late, this cup is half a day
early, and pacing itself is only reasonable.
"""

import os

LINE = (
    "I'm not slow — you set my auto-brew for 6 p.m., not 6 a.m. "
    "This Monday cup is twelve hours early; I'm pacing myself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
