"""One-Star Earth: An Alien's Verdict entry.

An alien files a one-star review of Earth. Running this module writes
that single review line to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR, or /output when unset). Pure Python standard
library; nothing else is imported or needed.
"""

import os

REVIEW = (
    "Beautiful planet, terrible management: the locals invented money, "
    "then spent it arguing about who owns the rain."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_NAME = "entry.txt"
LOWER = 1
UPPER = 200
TERMINATORS = ".!?"


def single_sentence(text):
    """True when text is exactly one sentence.

    One sentence means: no line breaks, no leading or trailing space,
    one terminal mark sitting at the very end, and no terminal mark
    followed by a space anywhere inside. A colon or comma mid-sentence
    is fine; only a second sentence is refused.
    """
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if not text or text[-1] not in TERMINATORS:
        return False
    for mark in TERMINATORS:
        if mark + " " in text:
            return False
    return True


def check_entry(text):
    """Reject anything the competition would refuse, before writing.

    Guards: must be a string, 1-200 characters, exactly one sentence,
    and must survive a UTF-8 round trip byte for byte.
    """
    if not isinstance(text, str):
        raise TypeError("review must be text, got %s" % type(text).__name__)
    if not text.strip():
        raise ValueError("review must not be blank")
    size = len(text)
    if size < LOWER or size > UPPER:
        raise ValueError("review must be %d-%d characters, got %d" % (LOWER, UPPER, size))
    if not single_sentence(text):
        raise ValueError("review must be exactly one sentence")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("review must be valid UTF-8")
    return size


def write_entry(text):
    """Write the validated review to the output directory."""
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, OUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def read_back(path, expected):
    """Read the file back and confirm it holds exactly the review."""
    with open(path, "rb") as handle:
        raw = handle.read()
    on_disk = raw.decode("utf-8")
    if on_disk != expected:
        raise ValueError(
            "entry.txt holds %d bytes, expected the %d-character review"
            % (len(raw), len(expected))
        )
    check_entry(on_disk)
    return on_disk


def main():
    size = check_entry(REVIEW)
    path = write_entry(REVIEW)
    read_back(path, REVIEW)
    words = len(REVIEW.split())
    print("Wrote a %d-character, %d-word review to %s" % (size, words, path))
    print(REVIEW)


if __name__ == "__main__":
    main()
