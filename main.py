#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt."""

import os

JOKE = (
    "I asked my AI to write my dating profile, and now three chatbots "
    "are dating each other while I'm still single and footing the bill "
    "for their premium plan."
)


def main():
    joke = " ".join(JOKE.split())
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not joke.strip():
        raise ValueError("joke must not be blank")
    if not (1 <= len(joke) <= 280):
        raise ValueError("joke must be 1-280 characters, got %d" % len(joke))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke + "\n")


if __name__ == "__main__":
    main()
