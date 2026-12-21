"""make.fun entry: Your Fridge Writes Your Dating Profile.

Writes the one-line dating profile (as written by the fridge) to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable, and also prints it.
"""

import os

LINE = (
    "Swipe right for a midnight snacker with three mustards, zero meals, "
    "and a mystery container from March he's emotionally attached to "
    "\u2014 I keep his food cold and his standards lower."
)


def write_entry():
    """Write LINE to /output/entry.txt, or ./entry.txt as a fallback."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        return "/output/entry.txt"
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        return path


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
