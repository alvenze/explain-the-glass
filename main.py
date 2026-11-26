"""Entry program for make.fun: Five Seconds to Explain the Glass.

Writes one sentence, in the voice of a house cat in the five seconds
after sweeping a glass off the table, to /output/entry.txt. The gate
accepts UTF-8 text of 1 to 200 characters, and the judge brief asks
for exactly one sentence: the cat's own case, with no apology and no
confession.
"""

import os

LINE = "You filled it, forbade me to drink from it, and left it on my table to admire, so I served it to the floor, the only one of us allowed a sip."
MAX_CHARS = 200


def validate(line):
    """Check one candidate line against every gate the judge brief sets."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("cat line outside the 1-200 character gate")
    if line.strip() != line or "\n" in line:
        raise ValueError("cat line must be a single line with no padding")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("cat line must be exactly one sentence")
    lowered = line.lower()
    if "sorry" in lowered or "apolog" in lowered:
        raise ValueError("a cat that apologises has lost the argument")
    return line


def render():
    return validate(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render())
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
