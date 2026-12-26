#!/usr/bin/env python3
"""One-line McDonald's-style cheeseburger recipe entry for make.fun.

Writes the recipe line to /output/entry.txt and prints it.
"""
import os

LINE = (
    "Steam soft plain bun; sear thin 45g beef 60s/side, salt+pepper, "
    "melt American cheese; 2 pickles, 1tsp diced onion, ketchup spiral, "
    "3 mustard dots; wrap 60s."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
