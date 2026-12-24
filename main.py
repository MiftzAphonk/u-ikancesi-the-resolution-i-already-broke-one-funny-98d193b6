"""Resolution confession: the break happens in minute one.

The joke is the how — the banned phone gets used to litigate
whether breaking the resolution at 12:01 technically counts.
"""

import os

CONFESSION = (
    "My resolution: no phone in bed. I broke it at 12:01 a.m., "
    "Googling 'does breaking a resolution at 12:01 count?'"
)


def write_entry() -> str:
    # Gate: one line, at most 160 characters.
    assert 1 <= len(CONFESSION) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)
    return CONFESSION


if __name__ == "__main__":
    write_entry()
