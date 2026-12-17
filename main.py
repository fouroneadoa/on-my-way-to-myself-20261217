"""Two Hours Late, One Perfect Excuse.

Writes a single text to the boss after oversleeping by two hours:
at most 25 words, 1-180 characters, UTF-8, to entry.txt (and output.txt).
"""

import os
from pathlib import Path

ENTRY = "Sorry, boss—I woke at 9:14, texted myself 'on my way' at 9:15, and for one beautiful minute we both believed it."


def check_chars(text):
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    return len(text)


def check_words(text):
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    return len(words)


def validate(text):
    check_chars(text)
    check_words(text)
    return text


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("output")


def main():
    text = validate(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    payload = text + "\n"
    (out / "entry.txt").write_text(payload, encoding="utf-8")
    (out / "output.txt").write_text(payload, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
