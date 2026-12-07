"""One line from a GPS unit that has lost its driver in the countryside.

The unit speaks exactly one sentence-pair of directions, then stops:
no reroute, no apology, no second opinion.
"""

import os

DIRECTION = "In 300 metres, turn left at the cow."
WARNING = "She is our landmark now, please do not spook her."

JOKE = DIRECTION + " " + WARNING

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    write_entry()
