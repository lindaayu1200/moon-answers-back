#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes the entry line to /output/entry.txt, falling back to
./output/entry.txt next to this script when /output is not writable.
"""

from pathlib import Path

ENTRY_LINE = (
    "You've been wishing on a rock that fakes its glow with borrowed sunlight. "
    "Wishes are a star department — I just cover nights. Your howls were lovely. "
    "Your promises? Relax: I wane out of mine every month too."
)


def _write_entry(path: Path) -> None:
    """Create the parent directory and write the single entry line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_LINE + "\n", encoding="utf-8")


def main() -> int:
    assert 1 <= len(ENTRY_LINE) <= 240, "entry line must be 1-240 characters"

    try:
        _write_entry(Path("/output/entry.txt"))
    except OSError:
        # /output may be missing or read-only in the judging sandbox.
        script_dir = Path(__file__).resolve().parent
        _write_entry(script_dir / "output" / "entry.txt")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
