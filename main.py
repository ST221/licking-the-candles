"""Writes one line spoken by the fridge light at 3 a.m. to entry.txt.

The output directory is $MAKEFUN_OUTPUT_DIR, or /output when it is unset.
No input, no network: the same line every run.
"""
import os

# v3: v2 (half a birthday cake, the dog licking the candles) placed 2220 of
# 6196 in round 1. Its excuse read as sad rather than mumbled, the dog is the
# field's default suspect, and the turn needed a second read. Here the light
# has watched this "every night", the excuse is the classic one heard mid-bite,
# and the blame lands on a son who no longer lives here: the last four words
# turn it at once.
LINE = (
    "Every night I watch him eat cold lasagna with his hands, "
    "'just evening out the edges'; at breakfast he blames his son, "
    "who moved out in August."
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
