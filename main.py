"""Your Phone at 3%: one-line comedy entry.

Writes the single entry line to /output/entry.txt deterministically.
"""

import os

# Champion after the internal pairwise tournament: the payoff
# ("while holding me") lands in the final words, 134 of 140 characters.
LINE = (
    "At 3%, my final wish is that you panic exactly as hard as you did "
    "at 100% when you couldn't find me for nine seconds while holding me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
