"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Joke construction: the line is voiced by the laptop itself, in a panicked
yet resigned tone, at the moment of death — "Please, no." is the setup,
and the punchline is the confession that the 47 tabs it died protecting
were worthless all along. Tab hoarding is the laptop-specific habit that
makes the voice unmistakably a laptop's, not a generic human's.

Writes that one line to /output/entry.txt. Deterministic, no network,
no secrets.
"""

import os

# The entry line: panicked laptop voice, 47-tabs punchline. Do not edit.
LINE = "Please, no. I still have 47 tabs open and none of them matter."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
