"""One Percent Goodbye.

A program whose sole job is to produce a single funny line about the
moment a phone dies at 1% battery. The line is written to entry.txt in the
output directory (OUTPUT_DIR, default /output).
"""

import os

# The winning line, chosen after drafting and ranking candidate one-liners
# against the judge's brief: on-topic, instantly recognisable, a surprise
# turn, warm rather than mocking, and tight enough to land in one breath.
JOKE = (
    "My phone hit 1% and my last text said 'I'll be right ther' "
    "\u2014 the final 'e' died on the charger's doorstep."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
