# printer-answers-u-mang
#
# Entry for "The Printer Finally Answers" (make.fun).
# Writes the office printer's one-line comeback to /output/entry.txt.
# The line is a fixed constant: the printer speaks in counted sheets,
# deadpan and weary, after years of jams, error codes and thumps.
#
# Why this line: a printer that has counted every sheet it ever fed
# would answer with numbers, not feelings. "Twelve jams. Zero
# apologies." is the machine's ledger, and "I am not the problem -
# I am the witness." turns the blame around in one read. The line
# needs no setup, fits on a sticker, and stays in the printer's own
# voice from the first word to the last.

import os

LINE = "I have printed 214,003 pages. Twelve jams. Zero apologies. I am not the problem \u2014 I am the witness."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
