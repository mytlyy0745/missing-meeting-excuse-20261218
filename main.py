"""Write a one-sentence excuse for missing a meeting to /output/entry.txt."""

import os

LINE = (
    "Sorry, I rehearsed my update in the shower, "
    "the shampoo bottles demanded an encore, and walking out mid-ovation felt rude."
)


def main() -> None:
    text = LINE + "\n"
    assert len(text) <= 150, f"entry too long: {len(text)} chars incl. newline"
    assert len(LINE.split()) <= 20, f"too many words: {len(LINE.split())}"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
    assert LINE.strip(), "entry must not be only whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    print(LINE)
    print(f"chars incl newline: {len(text)}")
    print(f"words: {len(LINE.split())}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
