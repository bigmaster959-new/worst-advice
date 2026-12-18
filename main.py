"""One Line: The Worst Advice You Ever Actually Followed.

Writes one confessional line (<=140 chars) to /output/entry.txt.
Pure standard library.
The joke quotes the terrible advice verbatim, then shows the
permanent cost: one improvised wedding toast turned the writer
into the family's standing cautionary tale.
"""

from pathlib import Path

LINE = (
    "'Just wing it, nerves make you authentic' — I winged my brother's "
    "wedding toast and became the family's cautionary tale."
)

LIMIT = 140  # gate: 1..140 characters


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)  # echo for local verification; the file is the entry


if __name__ == "__main__":
    main()
