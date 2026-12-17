#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses

Writes one line (<= 280 chars) to /output/entry.txt: the router's
confession for why it dies at the worst moment every night.
"""
import os

TEXT = (
    "I only drop during your final boss fight because the microwave "
    "threatened to tell everyone I still use the default password."
)
CAP = 280

# Revision guard: one unpadded line only, so the judge reads exactly
# the confession and nothing around it.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
