"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence — the backup plan for when the Wi-Fi dies
completely — to /output/entry.txt, as the competition gate requires.
When /output is not writable (a local run outside the grader sandbox),
falls back to ./output/entry.txt beside this file's working directory.

Revision notes (round 2)
------------------------
The round-1 sentence ran 177 characters, buried its joke between two
em-dash interruptions, and ended on the abstract "cancel the series".
This revision drafts five shorter alternatives and scores each on
three things the original lacked:

* visual  -- a concrete prop or scene you can picture instantly
* active  -- a backup plan someone actually *does*, not just narrates
* twist   -- a final beat that reframes the scene

Brevity breaks ties via a small length penalty, so the winner is the
punchiest line, not merely the longest setup. The interrogation gag
wins: one prop (desk lamp), one clear action, and the router
"confessing" lands the twist in the last few words.
"""

import os

# (sentence, visual, active, twist) -- scores are 0..5, judged above.
CANDIDATES = [
    (
        "When Wi-Fi dies, I sit the router under a desk lamp and "
        "interrogate it like a suspect until it confesses where it "
        "hid the internet.",
        5, 5, 5,
    ),
    (
        "When Wi-Fi dies, I declare the blinking router our campfire "
        "and make everyone tell a story until it comes back just to "
        "stop the singing.",
        4, 4, 4,
    ),
    (
        "When Wi-Fi dies, I start a support group around the router "
        "where we admit, one by one, how many times we refreshed "
        "the same page.",
        3, 4, 4,
    ),
    (
        "When Wi-Fi dies, I hand out snacks and a paper map for a "
        "heroic quest to the one corner of the house with a single "
        "bar of signal.",
        4, 5, 3,
    ),
    (
        "When Wi-Fi dies, I hold a flashlight under my chin and tell "
        "terrifying ghost stories about dial-up tones and busy "
        "signals.",
        4, 3, 3,
    ),
]


def score(candidate) -> float:
    """Visual + active + twist, minus a gentle penalty for length."""
    sentence, visual, active, twist = candidate
    return visual + active + twist - len(sentence) / 100.0


def pick_sentence() -> str:
    """Return the highest-scoring candidate after gate validation."""
    sentence = max(CANDIDATES, key=score)[0]
    validate(sentence)
    return sentence


def validate(sentence: str) -> None:
    """Enforce the gate: one sentence, 1-240 chars, no links/names."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence length {len(sentence)} outside 1-240")
    if sum(sentence.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "http" in sentence or "@" in sentence or "/" in sentence:
        raise ValueError("entry must not contain links or handles")
    sentence.encode("utf-8")  # raises if not encodable as UTF-8


SENTENCE = pick_sentence()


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
