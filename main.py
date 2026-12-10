"""Export the saved houseplant line exactly as stored."""

import os
from pathlib import Path


def entry_locations() -> tuple[Path, str]:
    """Find the adjacent source and honor any configured output directory."""
    repository_dir = Path(os.path.dirname(os.path.abspath(__file__)))
    requested_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if requested_dir is None:
        requested_dir = os.fspath(repository_dir / "output")
    return repository_dir / "entry.txt", requested_dir


def deliver_note() -> None:
    """Read the whole note before creating or replacing the destination."""
    original, destination_folder = entry_locations()
    payload = original.read_bytes()
    os.makedirs(destination_folder, exist_ok=True)
    (Path(destination_folder) / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    deliver_note()
