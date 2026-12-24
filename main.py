"""Broke It at 12:01, Googling If It Counts.

111 characters, inside the 160-character gate. Resolution named, break confessed in the first minute of the year, and the how is the joke: using the banned phone to litigate whether it counts.
"""
import os

ENTRY = "My resolution: no phone in bed. I broke it at 12:01 a.m., Googling 'does breaking a resolution at 12:01 count?'"

assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
