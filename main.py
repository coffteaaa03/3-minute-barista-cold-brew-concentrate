"""The 3-Minute Barista Cold Brew Concentrate Formula entry.

Writes the frozen tournament-winning recipe to /output/entry.txt.
The entry wording is byte-identical to the judged winner and must
not change; only the surrounding scaffolding may be revised.
"""

import os

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

ENTRY = "150g coarse coffee+750g cold water in 1L jar; stir, steep 16h in fridge. Rinse paper filter first so it steals no flavor; strain, never squeeze. Dilute 1 part to 2 parts water."


def main():
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
