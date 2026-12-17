"""Write the pillow's one-line alibi to /output/entry.txt."""

import os

TEXT = "Fine, I'm memory foam—I finally nailed his exact neck curve, wouldn't rebound for Derek's 8:15 honks, and now I'm zip-tied in a Goodwill bag."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
