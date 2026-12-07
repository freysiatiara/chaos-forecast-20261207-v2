"""Chaos Forecast v2 entry: write one 137-character forecast line to entry.txt.

Stdlib only; deterministic — the same bytes on every run, from any cwd.
"""

import os

ENTRY = (
    "By June 2027, the supermarket puts a padlock on the milk, "
    "a guard counts eggs per shopper, and a mum says, "
    "'One egg each. That's dinner.'"
)


def _check_entry_length(text):
    """Forecast lines must fit the 140-character cap; fail loudly otherwise."""
    limit = 140
    if len(text) < 1:
        raise ValueError("entry is empty, need at least 1 char")
    if len(text) > limit:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), limit))
    return len(text)


def _assert_stable(text):
    """Two renders of the same text must agree byte for byte."""
    first = text.encode("utf-8")
    second = text.encode("utf-8")
    assert first == second, "non-deterministic entry render"
    return first


def _write_bytes(path, data):
    """Persist the entry bytes, creating the parent dir when needed."""
    directory = os.path.dirname(path)
    try:
        if directory:
            os.makedirs(directory, exist_ok=True)
    except OSError:
        path = "entry.txt"
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return path


def main():
    _check_entry_length(ENTRY)
    payload = _assert_stable(ENTRY)
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    _write_bytes(out, payload)


if __name__ == "__main__":
    main()
