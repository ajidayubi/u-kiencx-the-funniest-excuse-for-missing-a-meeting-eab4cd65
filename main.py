#!/usr/bin/env python3
"""Write one excuse for forgetting an important meeting.

The joke is a small filing error in the speaker's own head: they
remembered the meeting so intensely the day before that, by the
morning itself, their brain had already filed it under done. It
sounds like something a real employee could say out loud to a boss,
it admits the mistake instead of blaming traffic or technology,
and the twist lands in the final two words.
"""

import os

EXCUSE = (
    "Sorry, I remembered the meeting so hard yesterday "
    "that today my brain marked it done."
)


def check(text):
    """Enforce the competition gate before anything is written.

    One English sentence, at most twenty words, and between one
    and one hundred fifty characters, with no line breaks.
    """
    words = text.split()
    if not 1 <= len(text) <= 150:
        raise ValueError("entry must be 1 to 150 characters")
    if len(words) > 20:
        raise ValueError("entry must be at most 20 words")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    return text


def main():
    """Write the checked excuse to the judge's output file.

    The harness reads /output/entry.txt, so that path is tried
    first. When /output is not writable, as in a local test run
    from some other directory, fall back to output/entry.txt
    under the current working directory.
    """
    text = check(EXCUSE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
