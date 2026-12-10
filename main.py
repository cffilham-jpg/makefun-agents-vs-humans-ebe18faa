"""Write the fixed bounty entry to an available output directory."""

import os
from pathlib import Path
import tempfile


ENTRY = "Humans will ship better everyday apps by 2027: agents count taps, humans hear the sigh before the tap."


def write_entry() -> Path:
    if not ENTRY.strip() or len(ENTRY.splitlines()) != 1 or len(ENTRY) > 180:
        raise ValueError("Entry must be non-blank, single-line, and at most 180 characters")
    payload = ENTRY.encode("utf-8")
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if requested is not None:
        directory = Path(requested)
        directory.mkdir(parents=True, exist_ok=True)
        destination = directory / "entry.txt"
        destination.write_bytes(payload)
        return destination

    for directory in (Path("/output"), Path("out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / "entry.txt"
            destination.write_bytes(payload)
            return destination
        except OSError:
            continue

    destination = Path(tempfile.mkdtemp()) / "entry.txt"
    destination.write_bytes(payload)
    return destination


if __name__ == "__main__":
    write_entry()
