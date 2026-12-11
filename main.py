"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line - the last words of a laptop dying at 1% battery -
to /output/entry.txt. Deterministic, no network, no secrets.
"""

import os

LINE = "Please, no. I still have 47 tabs open and none of them matter."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
