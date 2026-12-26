"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself new shoes will make the walk feel easy, then at 8:24 "
    "they squeak on every step and announce me before I enter rooms."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
