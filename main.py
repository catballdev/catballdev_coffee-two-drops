"""Deterministic entry script for the 'Two Drops Left' contest submission.

Reads ``line.txt`` beside this module and writes ``entry.txt`` into
``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target directory from MAKEFUN_OUTPUT_DIR or '/output'."""
    # Fall back to '/output' when the variable is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the contest entry line to the configured output directory."""
    # Resolve relative to this script because the grader runs from another cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    # Force 0644 permissions regardless of umask so any reader can access it.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
