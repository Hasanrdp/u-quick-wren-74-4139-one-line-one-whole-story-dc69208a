"""One Line, One Whole Story.

A program that writes one complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands, in a single line.
Deterministic: the same bytes on every run, verified against a pin
before anything is written.
"""
import hashlib
import os

STORY = ("He counted the pills into her palm every night for a decade, "
         "and on the night he forgot, she counted them into his.")
EXPECTED_SHA256 = "e3948e9a8a5a6d13756e4c76ec46bbc054a2306e48ecaf658fb56b9a41102cb4"
EXPECTED_BYTES = 115


def main():
    data = STORY.encode("utf-8")
    assert 1 <= len(STORY) <= 240 and STORY.strip(), "gate: 1-240 chars"
    assert len(data) == EXPECTED_BYTES, "byte count changed"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "text changed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "written bytes differ from pinned story"
    print(STORY)


if __name__ == "__main__":
    main()
