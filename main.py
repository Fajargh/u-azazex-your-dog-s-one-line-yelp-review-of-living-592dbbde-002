"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review, from the dog's point of view,
to /output/entry.txt. The line must be 1-199 characters.
"""

from pathlib import Path

LINE = (
    "4/5: He apologizes to the robot vacuum, Kevin, when it bumps a chair, "
    "but calls me dramatic for sighing at my empty bowl. "
    "I stay: Kevin has never once scratched behind my ears."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} characters, cap is 199"
    assert LINE.strip(), "entry must not be only whitespace"

    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
