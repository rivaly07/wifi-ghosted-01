"""make.fun entry for "One Word for Your Wi-Fi".

The entry is a single word for a home Wi-Fi network that shows full
bars, claims it is connected, and then does nothing at all.
"""

import os
import sys

WORD = "Ghosted"


def build_entry():
    """Validate the entry word and return it; raise AssertionError if it fails the gate."""
    assert isinstance(WORD, str), "WORD must be a string"
    assert WORD.strip(), "WORD must not be only whitespace"
    # A str that cannot be encoded to UTF-8 is not a valid entry.
    WORD.encode("utf-8")
    return WORD


def main():
    try:
        word = build_entry()
    except (AssertionError, UnicodeEncodeError) as exc:
        print("gate refused entry: %s" % (exc,), file=sys.stderr)
        raise SystemExit(1)

    data = word.encode("utf-8")
    n = len(data)
    if not 1 <= n <= 20:
        print("gate refused entry: %d bytes is outside 1-20" % n, file=sys.stderr)
        raise SystemExit(1)

    out = os.environ.get("OUTPUT", "/output/entry.txt")

    parent = os.path.dirname(out)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError as exc:
            print("cannot create %s: %s" % (parent, exc), file=sys.stderr)
            raise SystemExit(1)

    try:
        with open(out, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        print("cannot write %s: %s" % (out, exc), file=sys.stderr)
        raise SystemExit(1)

    print(len(data))
    print(word)


if __name__ == "__main__":
    main()
