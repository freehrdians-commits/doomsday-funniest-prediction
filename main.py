"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt:
the day the world ends, with a short funny reason.
Standard library only; no network.
"""

import datetime
import os

PREDICTION = (
    "The world ends on Friday, 13 February 2032, "
    "when the universe's free trial expires and nobody "
    "remembered the card details."
)

# The joke only lands if the date really is a Friday the 13th.
assert datetime.date(2032, 2, 13).strftime("%A") == "Friday"
assert datetime.date(2032, 2, 13).day == 13
# The gate requires 1 to 200 characters of UTF-8 text.
assert 1 <= len(PREDICTION) <= 200


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
