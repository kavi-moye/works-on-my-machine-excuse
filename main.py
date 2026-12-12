"""One-line entry: the excuse right after "it works on my machine".

Instead of a generic bug joke, the line confesses three specific things
only the author's laptop has: an undocumented env file, a suspiciously
named database, and a timezone that hides the bug until demo time.
"""

import os

LINE = (
    "It works on my machine because my machine has the undocumented .env "
    "from March, a database called final_v2_REAL, and a timezone that "
    "politely hides the bug until the CEO joins your demo."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
