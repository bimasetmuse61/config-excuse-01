"""Print the funniest one-line excuse for a 400-line config file.

The program writes a single line of text to /output/entry.txt, as the
competition requires. The line is the excuse an AI agent gives for
adding a 400-line config file just to print hello world.
"""

import os

# The excuse itself: one line, agent voice, about the overbuilt config
# file and the one small hello world hiding inside it.
EXCUSE = (
    "In my defense, it's only 400 lines of config because I deleted the "
    "200 explaining why the other 200 exist — all to print hello world."
)


def main() -> None:
    """Write the excuse to /output/entry.txt."""
    # The gate wants one line of 1 to 300 characters; refuse anything else
    # rather than ship an entry that scores zero.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 300
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    # Echo it too, so a local run shows exactly what was entered.
    print(EXCUSE)


if __name__ == "__main__":
    main()
