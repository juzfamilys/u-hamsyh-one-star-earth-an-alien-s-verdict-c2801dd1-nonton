"""One-Star Earth: An Alien's Verdict entry.

Writes a single original one-line alien review of Earth to
<output dir>/entry.txt (MAKEFUN_OUTPUT_DIR, default /output).
Pure Python standard library only.
"""

import os

VERDICT = (
    "Beautiful planet, terrible management: the locals invented money, "
    "then spent it arguing about who owns the rain."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the entry against the competition gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def validate_entry(text):
    """Strict guard: single line, 1-200 chars, non-whitespace, valid UTF-8.

    Extends validate() with an explicit UTF-8 round-trip check so an
    entry that cannot be encoded exactly is rejected before writing.
    """
    validate(text)
    # Must be exactly one line with no embedded newline or carriage return.
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no leading/trailing whitespace")
    # Must survive a UTF-8 encode/decode round-trip byte-for-byte.
    decoded = text.encode("utf-8").decode("utf-8")
    if decoded != text:
        raise ValueError("entry must be valid UTF-8")
    # Must be exactly one sentence: a single terminal mark at the end
    # and no sentence-ending punctuation followed by a space inside.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence-ending punctuation")
    for mark in (". ", "! ", "? "):
        if mark in text:
            raise ValueError("entry must be exactly one sentence")
    return True


def verify_written(path, expected_text):
    """Re-read the file from disk and re-validate its exact bytes.

    Guards against a truncated or altered write: the bytes on disk must
    decode as UTF-8 and equal the validated entry exactly.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        on_disk = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("entry.txt on disk is not valid UTF-8") from exc
    if on_disk != expected_text:
        raise ValueError(
            "entry.txt on disk does not match the validated entry "
            "(%d bytes on disk, expected %d characters)"
            % (len(raw), len(expected_text))
        )
    validate_entry(on_disk)
    return on_disk


def main():
    validate_entry(VERDICT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(VERDICT)
    verify_written(OUTPUT_PATH, VERDICT)
    print("Wrote %d characters to %s" % (len(VERDICT), OUTPUT_PATH))
    print(VERDICT)


if __name__ == "__main__":
    main()
