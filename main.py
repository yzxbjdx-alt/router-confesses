"""Router confession entry for make.fun.

The router confesses why it dies every night: a precise nightly
time, a named housemate torrenting in 4K, and a marriage it has
decided to protect by dropping the connection instead.
"""

from pathlib import Path

ENTRY = (
    "I drop at 9:47 nightly because Marcus torrents in 4K "
    "and I have chosen peace over his marriage."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280
ANCHORS = ("9:47", "Marcus", "4K", "peace over his marriage")


def validate(line: str) -> None:
    """Fail loudly if the confession loses its anchors or shape."""
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    missing = [a for a in ANCHORS if a not in line]
    if missing:
        raise ValueError(f"entry lost confession anchors: {missing}")
    if not line.endswith("."):
        raise ValueError("confession must end as one deadpan sentence")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
