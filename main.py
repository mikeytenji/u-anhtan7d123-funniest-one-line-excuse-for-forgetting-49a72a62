"""One-line excuse entry writer.

The joke: mom explains a dream in full cast order, scene by scene, all
the way to the credits -- and by then the forgotten text has aged so
long it has grandchildren. The escalation of duration is the punchline:
a phone call about a dream outlasts generations.
"""

import os
from pathlib import Path

ENTRY = (
    "My mom called to explain a dream in full cast order, and by the time "
    "she reached the credits, your text had grandchildren."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(text) != 122:
        raise ValueError("entry must be exactly 122 characters")
    if chr(10) in text or chr(13) in text:
        raise ValueError("entry must be a single line")
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have edge or double spaces")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must end with exactly one period")


def main():
    validate(ENTRY)
    # Output directory comes from the environment; default is /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + chr(10), encoding="utf-8")


if __name__ == "__main__":
    main()
