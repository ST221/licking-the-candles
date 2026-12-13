"""Writes one line spoken by the fridge light at 3 a.m. to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v2: v1 only sounded like the light at its very end, its dog blame was the
# default pick, and "I'm the only one who knows" turned nothing. Here the light
# speaks from the first word, the excuse has its own bad logic, and the last
# clause flips the blame: the dog was in on it.
LINE = (
    "I stay lit while he eats half a birthday cake from the box: "
    "'it's nobody's birthday anymore'; at breakfast he blames the dog, "
    "who was here licking the candles."
)


def check(line: str) -> None:
    """Fail loudly if the line breaks the gate: 1-160 characters, one line."""
    assert line.strip(), "empty line"
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
