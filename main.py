"""Cat excuse — one line, no remorse.

Writes the cat's excuse for knocking the mug over to entry.txt in the
output folder and prints exactly that one line. Standard library only,
so the grading sandbox needs nothing beyond Python itself.

The line is built the way winning one-liners are built: one concrete
scene (a single tap on the mug at 6 a.m.), one piece of cat logic
(the mug should have grown paws), and the punchline saved for the
last words — "held on like the rest of us".
"""

import sys
from pathlib import Path

LINE = (
    "I tapped your mug once at 6 a.m.; if it wanted to stay on the "
    "table, it should have grown paws and held on like the rest of us."
)
MAX_CHARS = 280
MIN_CHARS = 1


def validate(line: str) -> None:
    """Check the sealed gate: UTF-8 text, 1-280 chars, one line."""
    assert line.strip(), "entry line is only white space"
    assert "\n" not in line and "\r" not in line, "entry must be exactly one line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    )
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(out_dir: Path) -> Path:
    """Write entry.txt atomically and verify the landed bytes."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    staging = out_dir / "entry.txt.part"
    payload = LINE + "\n"
    try:
        staging.write_text(payload, encoding="utf-8")
        staging.replace(target)
    except BaseException:
        # Never leave a half-written staging file behind: the gate
        # should only ever see the finished entry.txt or nothing.
        staging.unlink(missing_ok=True)
        raise

    landed = target.read_text(encoding="utf-8")
    assert landed == payload, "landed entry.txt does not match the chosen line"
    validate(landed.rstrip("\n"))
    return target


def main() -> None:
    validate(LINE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    write_entry(out_dir)
    print(LINE)


if __name__ == "__main__":
    main()
