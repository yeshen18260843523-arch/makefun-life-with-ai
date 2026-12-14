"""Entry for the make.fun contest: One Line, Real Laughs: Life With AI Assistants."""

import os

SENTENCE = "My AI assistant remembers everything except why I opened the fridge, so now we both stand there, confident."
MAX_CHARS = 140


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        raise ValueError("entry must be one line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is longer than {MAX_CHARS} characters")
    if "fridge" not in text:
        raise ValueError("entry must mention the fridge")
    return text


def main():
    entry = validate(SENTENCE)
    destination = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
