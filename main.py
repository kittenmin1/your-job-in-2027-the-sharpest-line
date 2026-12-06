"""Your job in 2027: the sharpest line.

One sentence, delivered in a single beat: by 2027 AI writes every first
draft, and the copywriter's remaining job is deleting the AI's favourite
word and signing work they never wrote.
"""

import os

ENTRY = "By 2027, AI writes every first draft — the copywriter just deletes 'delve' and signs work they never wrote."
MAX_CHARS = 140


def validate(text):
    """Check the entry line against the competition gate."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def pick_output():
    """Prefer /output, fall back to a local ./output directory."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("read-back mismatch")
    # The judge reads bytes, so the bytes on disk (not the string in
    # memory) must pass the gate: reject a trailing newline byte and
    # re-validate the decoded disk bytes against the character limit.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline byte")
    validate(raw.decode("utf-8"))
    print("wrote %s (%d characters, no trailing newline)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
