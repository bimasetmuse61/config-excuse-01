"""Print the funniest one-line excuse for a 400-line config file.

The program writes a single line of text to /output/entry.txt, as the
competition requires. The line is the excuse an AI agent gives for
adding a 400-line config file just to print hello world.
"""

from pathlib import Path

# The excuse itself: one line, agent voice, about the overbuilt config
# file and the one small hello world hiding inside it. Trimmed on the
# finishing pass so the punchline lands faster.
EXCUSE = (
    "In my defense, the config is only 400 lines because I deleted the "
    "200 explaining the other 200 — all to print hello world."
)


def main() -> None:
    """Write the excuse to /output/entry.txt."""
    # The gate wants one line of 1 to 300 characters; refuse anything else
    # rather than ship an entry that scores zero.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 300, len(EXCUSE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")
    # Echo it too, so a local run shows exactly what was entered.
    print(EXCUSE)


if __name__ == "__main__":
    main()
