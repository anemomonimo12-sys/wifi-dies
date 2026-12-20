"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence — the backup plan for when the Wi-Fi dies
completely — to /output/entry.txt, as the competition gate requires.
When /output is not writable (a local run outside the grader sandbox),
falls back to ./output/entry.txt beside this file's working directory.
"""

import os

SENTENCE = (
    "When Wi-Fi dies, I narrate the house in a grave documentary voice "
    "— \"the humans circle the router, rediscovering eye contact\" — "
    "until someone fixes it just to cancel the series."
)


def write_entry() -> str:
    """Write the sentence to /output/entry.txt; return the path used."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(SENTENCE)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    print(write_entry())
