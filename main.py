#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses

Writes the entry text (<= 280 chars) to /output/entry.txt.
"""
import os

TEXT = 'I only drop during your final boss fight because the microwave threatened to tell everyone I still use the default password.'
CAP = 280

# Revision guard: no padding, so the judge reads exactly the entry text.
assert TEXT.strip() == TEXT, "no padding around the text"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
